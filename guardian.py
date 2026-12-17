import csv

import os

import re

import time

from datetime import datetime

from concurrent.futures import ThreadPoolExecutor, as_completed


import yaml

from netmiko import ConnectHandler



# ==================================================

# 1. LOAD CONFIGURATION

# ==================================================


BASE_DIR = os.path.dirname(os.path.abspath(__file__))



def load_yaml(filename):

    """Membaca konfigurasi YAML."""


    filepath = os.path.join(BASE_DIR, filename)


    with open(filepath, encoding="utf-8") as file:

        return yaml.safe_load(file)



POLICY = load_yaml("desired_state.yaml")

INVENTORY = load_yaml("inventory.yaml")


NPM_XYZ = POLICY["npm_xyz"]

SYSLOG_SERVER = POLICY["syslog_server"]


POLL_INTERVAL = POLICY["guardian"]["poll_interval"]

MAX_CYCLES = 2


CSV_FILE = os.path.join(

    BASE_DIR,

    f"monitoring_log_{NPM_XYZ}.csv"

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

    """Memeriksa hostname perangkat."""


    prompt = connection.find_prompt().strip()


    actual = re.sub(r"[#>]\s*$", "", prompt).strip()


    status = (

        "COMPLIANT"

        if actual == expected

        else "DRIFT"

    )


    return "GS-01", "hostname", expected, actual, status



# ==================================================

# 4. GS-02: CHECK SYSLOG

# ==================================================


def check_syslog(connection, expected):

    """Memeriksa konfigurasi Syslog."""


    output = connection.send_command(

        "show running-config"

    )


    expected_line = f"logging host {expected}"


    lines = [

        line.strip()

        for line in output.splitlines()

        if "logging" in line.lower()

    ]


    found = any(

        re.search(

            rf"^logging\s+(?:host\s+)?{re.escape(expected)}(?:\s|$)",

            line,

            re.IGNORECASE,

        )

        for line in lines

    )


    if found:

        actual = next(

            line for line in lines

            if re.search(

                rf"^logging\s+(?:host\s+)?{re.escape(expected)}(?:\s|$)",

                line,

                re.IGNORECASE,

            )

        )

        status = "COMPLIANT"


    elif lines:

        actual = "; ".join(lines)

        status = "DRIFT"


    else:

        actual = "missing"

        status = "DRIFT"


    return "GS-02", "syslog", expected_line, actual, status



# ==================================================

# 5. GS-03: CHECK LOOPBACK

# ==================================================


def check_loopback(connection, policy):

    """Memeriksa status, IP, dan description Loopback."""


    name = policy["name"]

    expected_ip = f"{policy['ip']}/32"

    expected_description = policy["description"]


    interface_output = connection.send_command(

        f"show interfaces {name}"

    )


    config_output = connection.send_command(

        f"show running-config interface {name}"

    )


    ip_output = connection.send_command(

        f"show ip interface {name}"

    )


    problems = []


    if re.search(

        rf"{re.escape(name)} is up, line protocol is up",

        interface_output,

        re.IGNORECASE,

    ):

        actual_status = "up"


    elif "administratively down" in interface_output.lower():

        actual_status = "shutdown"

        problems.append("shutdown")


    else:

        actual_status = "down"

        problems.append("down")


    ip_match = re.search(

        r"Internet address is (\S+)",

        ip_output,

        re.IGNORECASE,

    )


    actual_ip = (

        ip_match.group(1)

        if ip_match

        else "missing"

    )


    if actual_ip != expected_ip:

        problems.append(f"IP {actual_ip}")


    description_match = re.search(

        r"^\s*description\s+(.+)$",

        config_output,

        re.MULTILINE | re.IGNORECASE,

    )


    actual_description = (

        description_match.group(1).strip()

        if description_match

        else "missing"

    )


    if actual_description != expected_description:

        problems.append(

            f"description {actual_description}"

        )


    if problems:

        actual = "; ".join(problems)

        status = "DRIFT"


    else:

        actual = (

            f"{actual_status}, IP {actual_ip}, "

            "description correct"

        )

        status = "COMPLIANT"


    expected = (

        f"up, {expected_ip}, "

        f"{expected_description}"

    )


    return "GS-03", name, expected, actual, status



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


    return "GS-04", "VLAN", expected, actual, status



# ==================================================

# 7. POLL ONE DEVICE

# ==================================================


def poll_device(device, cycle):

    """Memeriksa satu perangkat dengan satu sesi SSH."""


    timestamp = datetime.now().astimezone().isoformat(

        timespec="seconds"

    )


    is_router = device["role"] == "routers"


    checks = [

        ("GS-01", "hostname", device["target_hostname"]),

        ("GS-02", "syslog", SYSLOG_SERVER),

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

            banner_timeout=60,

            auth_timeout=60,

        )


        if device["become"]:

            connection.enable()


        for code, item, expected in checks:


            if code == "GS-01":

                result = check_hostname(connection, expected)


            elif code == "GS-02":

                result = check_syslog(connection, expected)


            elif code == "GS-03":

                result = check_loopback(connection, expected)


            else:

                result = check_vlan(connection, expected)


            result_code, result_item, exp, actual, status = result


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

    """Memeriksa semua perangkat secara paralel."""


    results = []


    with ThreadPoolExecutor(

        max_workers=len(devices)

    ) as executor:


        futures = {

            executor.submit(

                poll_device,

                device,

                cycle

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

    """Membuat CSV jika belum tersedia."""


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

# 10. MAIN MONITORING

# ==================================================


def main():

    """Menjalankan Guardian Watch selama dua siklus."""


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

        f"Monitoring {names} every {POLL_INTERVAL}s"

    )


    device_order = {

        device["name"]: index

        for index, device in enumerate(devices)

    }


    for cycle in range(1, MAX_CYCLES + 1):


        start_time = time.perf_counter()


        current_time = datetime.now().astimezone().strftime(

            "%Y-%m-%d %H:%M:%S"

        )


        print(f"\n[{current_time}] === cycle {cycle} ===")


        rows = poll_all(devices, cycle)


        rows.sort(

            key=lambda row: (

                device_order[row["device"]],

                row["code"],

            )

        )


        write_csv(rows)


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


        elapsed = time.perf_counter() - start_time


        print(

            f"\npolled {len(devices)} devices "

            f"in {elapsed:.2f}s"

        )


        if cycle < MAX_CYCLES:

            time.sleep(POLL_INTERVAL)


    print(

        f"\n[GUARDIAN-{NPM_XYZ}] "

        "Monitoring completed: 2 cycles."

    )



# ==================================================

# 11. PROGRAM ENTRY POINT

# ==================================================


if __name__ == "__main__":

    main()

