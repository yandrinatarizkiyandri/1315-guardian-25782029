#!/usr/bin/env python3


"""

Pengujian GS-01 Hostname

NPM 029


Menguji prompt perangkat menggunakan metode

yang sama dengan Guardian Watch.

"""


import re

import yaml


from netmiko import ConnectHandler



# ==================================================

# 1. LOAD INVENTORY

# ==================================================


with open("inventory.yaml", encoding="utf-8") as file:

    inventory = yaml.safe_load(file)



variables = inventory["all"]["vars"]

children = inventory["all"]["children"]



# ==================================================

# 2. LOAD DEVICES

# ==================================================


devices = []


for group in ("routers", "switches"):


    hosts = children[group]["hosts"]


    for name, data in hosts.items():


        devices.append({

            "name": name,

            "host": data["ansible_host"],

            "expected": data["target_hostname"],

            "device_type": variables["netmiko_device_type"],

            "username": variables["ansible_user"],

            "password": variables["ansible_password"],

            "secret": variables.get(

                "ansible_become_pass", ""

            ),

            "become": variables.get(

                "ansible_become", False

            ),

        })



# ==================================================

# 3. GS-01 HOSTNAME TEST

# ==================================================


def check_hostname(connection, expected):


    """Memeriksa hostname menggunakan metode Watch asli."""


    prompt = connection.find_prompt().strip()


    actual = re.sub(

        r"[#>]\s*$",

        "",

        prompt

    ).strip()


    status = (

        "COMPLIANT"

        if actual == expected

        else "DRIFT"

    )


    return prompt, actual, status



# ==================================================

# 4. TEST ALL DEVICES

# ==================================================


def main():


    print("\n======================================")

    print("       GS-01 HOSTNAME TEST")

    print("             NPM 029")

    print("======================================")


    print(f"Total perangkat: {len(devices)}")


    for device in devices:


        print("\n--------------------------------------")

        print(f"DEVICE   : {device['name']}")

        print(f"IP       : {device['host']}")

        print(f"EXPECTED : {device['expected']}")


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


            prompt, actual, status = check_hostname(

                connection,

                device["expected"]

            )


            print(f"RAW PROMPT : {repr(prompt)}")

            print(f"ACTUAL     : {repr(actual)}")

            print(f"STATUS     : {status}")


            if status == "COMPLIANT":

                print("[OK] Hostname sesuai.")


            else:

                print("[DRIFT] Hostname tidak sesuai.")


        except Exception as error:


            print(f"[ERROR] {error}")


        finally:


            if connection is not None:

                connection.disconnect()


    print("\n======================================")

    print("       GS-01 TEST COMPLETED")

    print("======================================")



# ==================================================

# 5. PROGRAM ENTRY POINT

# ==================================================


if __name__ == "__main__":

    main()

