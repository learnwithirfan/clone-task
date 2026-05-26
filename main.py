file_path = "data/secret.txt"

flag = None

with open(file_path, "r") as file:
    for line in file:
        line = line.strip()

        # Look only for real FLAG::
        if line.startswith("FLAG::"):
            value = line.replace("FLAG::", "").strip()

            # Ignore fake flags
            if "FAKE" not in value:
                flag = value

print(flag)
