#!/usr/bin/env python3


"""

AUTOMATION NETWORK GUARDIAN

TASK 4 - NPM 029

WATCH + AUTO-HEAL + VERIFY + INCIDENT REPORT

"""


import csv

import os

import re

import time

import shutil

import subprocess

import yaml


from datetime import datetime

from concurrent.futures import ThreadPoolExecutor, as_completed

from netmiko import ConnectHandler



# ==================================================

# 1. LOAD CONFIGURATION

# ==================================================


BASE_DIR = os.path.dirname(os.path.abspath(__file__))



def load_yaml(filename):

    """Membaca file konfigurasi YAML."""


    filepath = os.path.join(BASE_DIR, filename)


    with open(filepath, encoding="utf-8") as file:

        return yaml.safe_load(file)



POLICY = load_yaml("desired_state.yaml")

INVENTORY = load_yaml("inventory.yaml")


NPM_XYZ = POLICY["npm_xyz"]

SYSLOG_SERVER = POLICY["syslog_server"]


POLL_INTERVAL = POLICY["guardian"]["poll_interval"]


MAX_CYCLES = 3


MAX_HEAL_ATTEMPTS = POLICY["guardian"].get(

    "max_heal_attempts", 3

)


CSV_FILE = os.path.join(

    BASE_DIR,

    f"monitoring_log_{NPM_XYZ}.csv"

)


REPORT_FILE = os.path.join(

    BASE_DIR,

    f"incident_report_{NPM_XYZ}.md"

)


PLAYBOOK = os.path.join(

    BASE_DIR,

    "deploy_golden.yaml"

)


INVENTORY_FILE = os.path.join(

    BASE_DIR,

    "inventory.yaml"

)


CSV_COLUMNS = [

    "timestamp",

    "cycle",

    "device",

    "code",

    "item",

    "expected",

    "actual",

    "status",

    "action",

]



# ==================================================

# 2. LOAD DEVICES

# ==================================================


def load_devices():

    """Mengambil perangkat dari inventory.yaml."""


    devices = []


    variables = INVENTORY["all"]["vars"]

    children = INVENTORY["all"]["children"]


    for group in ("routers", "switches"):


        hosts = children[group]["hosts"]


        for name, data in hosts.items():


            devices.append({

                "name": name,

                "role": group,

                "host": data["ansible_host"],

                "target_hostname": data["target_hostname"],

                "username": variables["ansible_user"],

                "password": variables["ansible_password"],

                "secret": variables.get(

                    "ansible_become_pass", ""

                ),

                "device_type": variables["netmiko_device_type"],

                "become": variables.get(

                    "ansible_become", False

                ),

            })


    return devices



# ==================================================

# 3. GS-01: CHECK HOSTNAME

# ==================================================


def check_hostname(connection, expected):

    """Memeriksa hostname langsung dari running-config."""


    output = connection.send_command(

        "show running-config | include ^hostname",

        strip_prompt=True,

        strip_command=True,

    )


    actual = ""


    for line in output.splitlines():


        line = line.strip()


        match = re.match(

            r"^hostname\s+(\S+)\s*\$",

            line,

            re.IGNORECASE,

        )


        if match:

            actual = match.group(1).strip()

            break


    if not actual:


        prompt = connection.find_prompt().strip()


        actual = re.sub(

            r"[#>]\s*\$",

            "",

            prompt,

        ).strip()


    actual = actual.strip().rstrip("#>").strip()


    status = (

        "COMPLIANT"

        if actual == expected

        else "DRIFT"

    )


    return (

        "GS-01",

        "hostname",

        expected,

        actual,

        status,

    )



# ==================================================

# 4. GS-02: CHECK SYSLOG

# ==================================================


def check_syslog(connection, expected):

    """Memeriksa konfigurasi Syslog server."""


    output = connection.send_command(

        "show running-config | include ^logging host"

    )


    expected_line = f"logging host {expected}"


    lines = [

        line.strip()

        for line in output.splitlines()

        if line.strip()

    ]


    if expected_line in lines:


        actual = expected_line

        status = "COMPLIANT"


    elif lines:


        actual = "; ".join(lines)

        status = "DRIFT"


    else:


        actual = "missing"

        status = "DRIFT"


    return (

        "GS-02",

        "syslog",

        expected_line,

        actual,

        status,

    )



# ==================================================

# 5. GS-03: CHECK LOOPBACK

# ==================================================


def check_loopback(connection, policy):

    """Memeriksa status, IP, dan description Loopback."""


    name = policy["name"]

    expected_ip = policy["ip"]

    expected_description = policy["description"]


    config_output = connection.send_command(

        f"show running-config interface {name}"

    )


    actual_description = ""


    for line in config_output.replace(

        "\r", ""

    ).splitlines():


        line = line.strip()


        if line.lower().startswith("description "):


            actual_description = line.split(

                None, 1

            )[1].strip()


            break


    if not actual_description:


        config_output = connection.send_command(

            f"show running-config | section ^interface {name}"

        )


        for line in config_output.replace(

            "\r", ""

        ).splitlines():


            line = line.strip()


            if line.lower().startswith("description "):


                actual_description = line.split(

                    None, 1

                )[1].strip()


                break


    brief_output = connection.send_command(

        f"show ip interface brief | include ^{name}"

    )


    interface_columns = None


    for line in brief_output.replace(

        "\r", ""

    ).splitlines():


        columns = line.split()


        if columns and columns[0].lower() == name.lower():


            interface_columns = columns

            break


    problems = []


    if interface_columns and len(interface_columns) >= 6:


        actual_ip = interface_columns[1]

        actual_status = interface_columns[-2].lower()

        actual_protocol = interface_columns[-1].lower()


    else:


        actual_ip = "missing"

        actual_status = "unknown"

        actual_protocol = "unknown"


    if actual_status != "up" or actual_protocol != "up":


        problems.append(

            f"status {actual_status}/{actual_protocol}"

        )


    if actual_ip != expected_ip:


        problems.append(

            f"IP {actual_ip}"

        )


    if actual_description != expected_description:


        problems.append(

            f"description {actual_description or 'missing'}"

        )


    expected = (

        f"up, {expected_ip}/32, {expected_description}"

    )


    if problems:


        actual = "; ".join(problems)

        status = "DRIFT"


    else:


        actual = (

            f"up, IP {actual_ip}/32, "

            "description correct"

        )


        status = "COMPLIANT"


    return (

        "GS-03",

        name,

        expected,

        actual,

        status,

    )



# ==================================================

# 6. GS-04: CHECK VLAN

# ==================================================


def check_vlan(connection, policy):

    """Memeriksa VLAN Guardian."""


    vlan_id = policy["id"]

    expected_name = policy["name"]


    output = connection.send_command(

        "show vlan brief"

    )


    match = re.search(

        rf"^\s*{vlan_id}\s+(\S+)\s+active\b",

        output,

        re.MULTILINE,

    )


    expected = f"VLAN {vlan_id} {expected_name}"


    if match:


        actual_name = match.group(1)

        actual = f"VLAN {vlan_id} {actual_name}"


        status = (

            "COMPLIANT"

            if actual_name == expected_name

            else "DRIFT"

        )


    else:


        actual = "missing"

        status = "DRIFT"


    return (

        "GS-04",

        "VLAN",

        expected,

        actual,

        status,

    )



# ==================================================

# 7. POLL ONE DEVICE

# ==================================================


def poll_device(device, cycle):

    """Memeriksa satu perangkat menggunakan Netmiko."""


    timestamp = datetime.now().astimezone().isoformat(

        timespec="seconds"

    )


    is_router = device["role"] == "routers"


    checks = [

        (

            "GS-01",

            "hostname",

            device["target_hostname"],

        ),

        (

            "GS-02",

            "syslog",

            SYSLOG_SERVER,

        ),

    ]


    if is_router:


        checks.append((

            "GS-03",

            POLICY["router_policy"]["loopback"]["name"],

            POLICY["router_policy"]["loopback"],

        ))


    else:


        checks.append((

            "GS-04",

            "VLAN",

            POLICY["switch_policy"]["critical_vlan"],

        ))


    rows = []

    connection = None


    try:


        connection = ConnectHandler(

            device_type=device["device_type"],

            host=device["host"],

            username=device["username"],

            password=device["password"],

            secret=device["secret"],

            timeout=60,

        )


        if device["become"]:

            connection.enable()


        for code, item, expected in checks:


            if code == "GS-01":


                result = check_hostname(

                    connection,

                    expected,

                )


            elif code == "GS-02":


                result = check_syslog(

                    connection,

                    expected,

                )


            elif code == "GS-03":


                result = check_loopback(

                    connection,

                    expected,

                )


            else:


                result = check_vlan(

                    connection,

                    expected,

                )


            (

                result_code,

                result_item,

                exp,

                actual,

                status,

            ) = result


            rows.append({

                "timestamp": timestamp,

                "cycle": cycle,

                "device": device["name"],

                "code": result_code,

                "item": result_item,

                "expected": exp,

                "actual": actual,

                "status": status,

                "action": "NONE",

            })


    except Exception as error:


        for code, item, expected in checks:


            if isinstance(expected, dict):


                if code == "GS-03":


                    exp = (

                        f"{expected['name']}, "

                        f"{expected['ip']}/32, "

                        f"{expected['description']}"

                    )


                else:


                    exp = (

                        f"VLAN {expected['id']} "

                        f"{expected['name']}"

                    )


            elif code == "GS-02":


                exp = f"logging host {expected}"


            else:


                exp = expected


            rows.append({

                "timestamp": timestamp,

                "cycle": cycle,

                "device": device["name"],

                "code": code,

                "item": item,

                "expected": exp,

                "actual": f"UNREACHABLE: {error}",

                "status": "UNREACHABLE",

                "action": "NONE",

            })


    finally:


        if connection is not None:

            connection.disconnect()


    return rows



# ==================================================

# 8. POLL ALL DEVICES

# ==================================================


def poll_all(devices, cycle):

    """Memeriksa seluruh perangkat secara paralel."""


    results = []


    with ThreadPoolExecutor(

        max_workers=len(devices)

    ) as executor:


        futures = {

            executor.submit(

                poll_device,

                device,

                cycle,

            ): device

            for device in devices

        }


        for future in as_completed(futures):

            results.extend(future.result())


    return results



# ==================================================

# 9. CSV LOGGING

# ==================================================


def initialize_csv():

    """Membuat file CSV jika belum tersedia."""


    if (

        not os.path.exists(CSV_FILE)

        or os.path.getsize(CSV_FILE) == 0

    ):


        with open(

            CSV_FILE,

            "w",

            newline="",

            encoding="utf-8",

        ) as file:


            writer = csv.DictWriter(

                file,

                fieldnames=CSV_COLUMNS,

            )


            writer.writeheader()



def write_csv(rows):

    """Menyimpan hasil pemeriksaan ke CSV."""


    with open(

        CSV_FILE,

        "a",

        newline="",

        encoding="utf-8",

    ) as file:


        writer = csv.DictWriter(

            file,

            fieldnames=CSV_COLUMNS,

        )


        writer.writerows(rows)



# ==================================================

# 10. INCIDENT REPORT

# ==================================================


def write_report(content):

    """Menambahkan catatan ke incident report."""


    with open(

        REPORT_FILE,

        "a",

        encoding="utf-8",

    ) as file:


        file.write(content + "\n\n")



def create_incident_report(number, timestamp, drift_rows):

    """Mencatat perangkat yang mengalami DRIFT."""


    content = [

        f"## Incident #{number}",

        f"- Detected: {timestamp}",

        "",

        "| Device | Check | Item | Expected | Actual |",

        "|---|---|---|---|---|",

    ]


    for row in drift_rows:


        content.append(

            f"| {row['device']} "

            f"| {row['code']} "

            f"| {row['item']} "

            f"| {row['expected']} "

            f"| {row['actual']} |"

        )


    write_report("\n".join(content))



# ==================================================

# 11. AUTO-HEAL

# ==================================================


def run_ansible(hosts):

    """Menjalankan Golden State pada perangkat DRIFT."""


    ansible_playbook = (

        shutil.which("ansible-playbook")

        or "ansible-playbook"

    )


    command = [

        ansible_playbook,

        "-i",

        INVENTORY_FILE,

        PLAYBOOK,

        "--limit",

        ",".join(hosts),

    ]


    print(

        "\n[AUTO-HEAL] Running: "

        f"deploy_golden.yaml --limit {','.join(hosts)}"

    )


    try:


        result = subprocess.run(

            command,

            cwd=BASE_DIR,

            capture_output=True,

            text=True,

            timeout=300,

        )


        output = (

            (result.stdout or "")

            + "\n"

            + (result.stderr or "")

        )


        print(output)


        recap_position = output.find("PLAY RECAP")


        if recap_position >= 0:

            recap = output[recap_position:]

        else:

            recap = output[-3000:]


        return result.returncode, recap


    except subprocess.TimeoutExpired:


        return 124, "Ansible timeout after 300 seconds."


    except Exception as error:


        return 1, str(error)



# ==================================================

# 12. TASK 4 MAIN

# ==================================================


def main():

    """Menjalankan Watch, Auto-Heal, Verify, dan Report."""


    devices = load_devices()


    if len(devices) != 7:


        raise ValueError(

            f"Inventory harus berisi 7 perangkat, "

            f"ditemukan {len(devices)}."

        )


    initialize_csv()


    names = ", ".join(

        device["name"]

        for device in devices

    )


    print(

        f"\n[GUARDIAN-{NPM_XYZ}] "

        f"Task 4 monitoring {names}"

    )


    print(

        f"[GUARDIAN-{NPM_XYZ}] "

        f"Maximum cycles: {MAX_CYCLES}"

    )


    device_order = {

        device["name"]: index

        for index, device in enumerate(devices)

    }


    cycle = 0

    incident_number = 0

    incident = None


    try:


        while cycle < MAX_CYCLES:


            cycle += 1

            start_time = time.perf_counter()


            current_time = datetime.now().astimezone().strftime(

                "%Y-%m-%d %H:%M:%S"

            )


            print(

                f"\n[{current_time}] === cycle "

                f"{cycle}/{MAX_CYCLES} ==="

            )


            # --------------------------------------

            # MONITORING

            # --------------------------------------


            rows = poll_all(devices, cycle)


            rows.sort(

                key=lambda row: (

                    device_order[row["device"]],

                    row["code"],

                )

            )


            drift_rows = [

                row for row in rows

                if row["status"] == "DRIFT"

            ]


            unreachable_devices = {

                row["device"]

                for row in rows

                if row["status"] == "UNREACHABLE"

            }


            drift_devices = sorted({

                row["device"]

                for row in drift_rows

                if row["device"] not in unreachable_devices

            })


            # --------------------------------------

            # INCIDENT DETECTION

            # --------------------------------------


            if drift_rows and incident is None:


                incident_number += 1


                detected_at = datetime.now().astimezone()


                incident = {

                    "number": incident_number,

                    "started_at": detected_at,

                    "attempts": 0,

                    "devices": set(),

                    "escalated": False,

                }


                print(

                    f"\n[INCIDENT #{incident_number}] "

                    "DRIFT detected."

                )


                create_incident_report(

                    incident_number,

                    detected_at.isoformat(

                        timespec="seconds"

                    ),

                    drift_rows,

                )


            if incident is not None:

                incident["devices"].update(drift_devices)


            # --------------------------------------

            # AUTO-HEAL

            # --------------------------------------


            if incident is not None and drift_rows:


                if incident["attempts"] < MAX_HEAL_ATTEMPTS:


                    if drift_devices:


                        incident["attempts"] += 1


                        print(

                            f"\n[AUTO-HEAL] "

                            f"attempt {incident['attempts']}/"

                            f"{MAX_HEAL_ATTEMPTS}"

                        )


                        print(

                            "[AUTO-HEAL] Target devices: "

                            + ", ".join(drift_devices)

                        )


                        for row in rows:


                            if (

                                row["device"] in drift_devices

                                and row["status"] == "DRIFT"

                            ):


                                row["action"] = "TRIGGER_ANSIBLE"


                        exit_code, recap = run_ansible(

                            drift_devices

                        )


                        print(

                            f"[AUTO-HEAL] Ansible exit code: "

                            f"{exit_code}"

                        )


                        write_report(

                            f"### Remediation attempt "

                            f"{incident['attempts']}\n"

                            f"- Target: {', '.join(drift_devices)}\n"

                            f"- Exit code: {exit_code}\n\n"

                            f"```text\n{recap}\n```"

                        )


                    else:


                        print(

                            "[WARNING] No reachable DRIFT "

                            "device available for Auto-Healing."

                        )


                elif not incident["escalated"]:


                    incident["escalated"] = True


                    print(

                        "\n[ESCALATE] Auto-Heal limit reached. "

                        "Waiting for human intervention."

                    )


                    write_report(

                        "### Escalation\n"

                        f"Still drifting after "

                        f"{MAX_HEAL_ATTEMPTS} attempts."

                    )


            # --------------------------------------

            # VERIFY RECOVERY

            # --------------------------------------


            if (

                incident is not None

                and not drift_rows

                and not unreachable_devices

            ):


                recovered_at = datetime.now().astimezone()


                recovery_seconds = (

                    recovered_at - incident["started_at"]

                ).total_seconds()


                for row in rows:


                    if row["device"] in incident["devices"]:

                        row["action"] = "VERIFIED_RECOVERED"


                print(

                    f"\n[RECOVERED] Incident "

                    f"#{incident['number']} closed, "

                    f"time to recover "

                    f"{recovery_seconds:.0f}s"

                )


                write_report(

                    "### RECOVERED\n"

                    f"- Verified: "

                    f"{recovered_at.isoformat(timespec='seconds')}\n"

                    f"- Time to recover: "

                    f"{recovery_seconds:.0f} seconds\n"

                    f"- Attempts: {incident['attempts']}"

                )


                incident = None


            # --------------------------------------

            # DISPLAY RESULTS

            # --------------------------------------


            for row in rows:


                if row["status"] == "COMPLIANT":

                    symbol = "OK"


                elif row["status"] == "DRIFT":

                    symbol = "DRIFT"


                else:

                    symbol = "UNREACHABLE"


                print(

                    f"[{symbol}] {row['device']} "

                    f"{row['code']} {row['item']} | "

                    f"expected: {row['expected']} | "

                    f"actual: {row['actual']}"

                )


            write_csv(rows)


            elapsed = time.perf_counter() - start_time


            print(

                f"\npolled {len(devices)} devices "

                f"in {elapsed:.2f}s"

            )


            # --------------------------------------

            # CYCLE CONTROL

            # --------------------------------------


            if cycle < MAX_CYCLES:


                print(

                    f"\n[GUARDIAN] Next cycle in "

                    f"{POLL_INTERVAL} seconds."

                )


                time.sleep(POLL_INTERVAL)


        # ------------------------------------------

        # FINISH TASK 4

        # ------------------------------------------


        print(

            f"\n========================================"

        )


        print(

            f"[GUARDIAN-{NPM_XYZ}] "

            f"TASK 4 COMPLETED"

        )


        print(

            f"Total cycles: {cycle}"

        )


        if incident is not None:


            print(

                f"[WARNING] Incident "

                f"#{incident['number']} is still open."

            )


            print(

                "[WARNING] Some DRIFT has not been recovered."

            )


        else:


            print(

                "[OK] No open incident remains."

            )


        print(

            "========================================"

        )


    except KeyboardInterrupt:


        print(

            f"\n\n[GUARDIAN-{NPM_XYZ}] "

            "Monitoring stopped by user."

        )


        if incident is not None:


            print(

                f"[WARNING] Incident "

                f"#{incident['number']} is still open."

            )



# ==================================================

# 13. PROGRAM ENTRY POINT

# ==================================================


if __name__ == "__main__":

    main()

