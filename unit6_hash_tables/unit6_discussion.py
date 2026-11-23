"""
====================================================
UNIT 6 DISCUSSION: Python Dictionaries as Hash Tables
====================================================

INSTRUCTIONS:
In this activity, you will work with Python dictionaries
to simulate the behavior of a hash table.

You will modify the provided starter code to demonstrate
common operations and explain key concepts.

Follow all TODO prompts in the code and ensure your output
clearly communicates what your program is doing at each step.

----------------------------------------------------
"""


def main():
    print("=== UNIT 6: DICTIONARIES AS HASH TABLES ===")

    # ===============================
    # TODO (Student): CREATE A HASH TABLE
    # ===============================
    #
    # Requirements:
    # 1. Create an empty dictionary.
    # 2. Add at least 5 key-value pairs.
    # 3. Add comments explaining how a dictionary
    #    behaves like a hash table.
    # 4. Display the contents of the dictionary.

    print("\n=== INSERT OPERATIONS ===")
    print("TODO: Create a dictionary and add multiple key-value pairs.")

    # List of keys to be added
    username = ["XxSamxX", "J_Bailey", "Mx.Bond", "Alex73", "c00l_us3rname"]
    # List of values to be added
    password = ["12345", "pasSw0rd", "asdfgh", "qui3tM0s3", "F!r3B4ll"]

    # 1. Create an empty dictionary.
    print("...Creating an empty dictionary.")
    projectDictionary = {}

    # 2. Add at least 5 key-value pairs.
    for index in range(len(username)):
        projectDictionary[username[index]] = password[index]
        print("...Added User:", username[index], "and Password:", password[index])

    # 4. Display the contents of the dictionary.
    print("...Dictionary:", projectDictionary)

    # 3. Add comments explaining how a dictionary behaves like a hash table.
    # Both data types map keys with values to a location.
    # Both data types do not allow duplicate keys


    # ===============================
    # TODO (Student): LOOKUP OPERATIONS
    # ===============================
    #
    # Requirements:
    # 1. Retrieve at least two existing keys.
    # 2. Clearly display the lookup results.
    # 3. Add meaningful comments to explain how the lookup works.

    print("\n=== LOOKUP OPERATIONS ===")
    print("TODO: Demonstrate successful key lookups.")

    # 1. Retrieve at least two existing keys.
    print("...Looking up user Mx.Bond in dictionary. ")
    print("...Result:", "Mx.Bond" in projectDictionary , "with password:" ,projectDictionary.get("Mx.Bond"))
    print("...Looking up user XxSamxX in dictionary. ")
    print("...Result:", "XxSamxX" in projectDictionary, "with password:" ,projectDictionary.get("XxSamxX"))

    # 2. Clearly display the lookup results.
    print("...Dictionary:", projectDictionary)

    # 3. Add meaningful comments to explain how the lookup works.
    # .get returns the value paired with the target key. If the key doesn't exist, then it returns None
    #...Or you have the option to enter what you want it to return eg .get("Cow", None)
    # "key in dict" checks if the key exists in the dictionary and returns true or false


    # ===============================
    # TODO (Student): UPDATE OPERATIONS
    # ===============================
    #
    # Requirements:
    # 1. Update the value associated with an existing key.
    # 2. Display the dictionary before and after the update.
    # 3. Use comments to explain what happens when an existing key is assigned
    #    a new value.

    print("\n=== UPDATE OPERATIONS ===")
    print("TODO: Demonstrate updating an existing key.")

    # 1. Update the value associated with an existing key.
    print("...Dictionary:", projectDictionary)
    print("...Updating password for user XxSamxX to G2nd@llf.")
    projectDictionary["XxSamxX"] = "G2nd@llf"
    # 2. Display the dictionary before and after the update.
    print("...Dictionary:", projectDictionary)

    # 1. Update the value associated with an existing key.
    print("...Dictionary:", projectDictionary)
    print("...Updating password for user J_Bailey to 5tr0ng3st-P4ssw0rd!.")
    projectDictionary["J_Bailey"] = "5tr0ng3st-P4ssw0rd!"
    # 2. Display the dictionary before and after the update.
    print("...Dictionary:", projectDictionary)

    # 3. Use comments to explain what happens when an existing key is assigned a new value.
    # The value is updated from the old value to the new one. The key stays the same


    # ===============================
    # TODO (Student): DELETE OPERATIONS
    # ===============================
    #
    # Requirements:
    # 1. Delete at least one key-value pair.
    # 2. Display the dictionary before and after deletion.
    # 3. Use comments to explain what happens when a key is removed.

    print("\n=== DELETE OPERATIONS ===")
    print("TODO: Demonstrate deleting a key-value pair.")

    # 2. Display the dictionary before and after deletion.
    print("...Dictionary:", projectDictionary)

    # 1. Delete at least one key-value pair.
    print("...Deleting user Mx. Bond from the dictionary.")
    print("...Deleted user Mx.Bond and their password:", projectDictionary.pop("Mx.Bond", "Does not exist"))

    # 2. Display the dictionary before and after deletion.
    print("...Dictionary:", projectDictionary)

    # 3. Use comments to explain what happens when a key is removed.
    # .pop removes the element from the dictionary and returns its value.
    # Unlike .get, you HAVE to manually enter what to return if the key does not exist
    # Could also use del dictionary[key] which just deletes without returning. Will throw an error if it doesn't exist


    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Lookup a missing key
    # - Delete a missing key safely
    # - Update a missing key
    # - Use an empty dictionary
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASES ===")
    print("TODO: Demonstrate and explain edge cases.")

    # - Use an empty dictionary
    # - Lookup a missing key
    print("...Creating an empty dictionary.")
    edgeCaseDictionary = {}
    print("...Dictionary:", edgeCaseDictionary)
    print("...Looking up user Anony-mongus in dictionary.")
    print("...Result:", edgeCaseDictionary.get("Anony-mongus", "Does not exist"))
    print("...Dictionary:", edgeCaseDictionary)

    # - Delete a missing key safely
    print("...Deleting user Anony-mongus from dictionary.")
    edgeCaseDictionary.pop("Anony-mongus", "Does not exist")
    print("...Dictionary:", edgeCaseDictionary)

    # - Update a missing key
    print("...Added user FeelGood_INC and their password G0r1l4z!")
    edgeCaseDictionary["FeelGood_INC"] = "G0r1l4z"
    print("...Dictionary:", edgeCaseDictionary)
    print("...Updating password for user FeelGood_INC to d4r3")
    edgeCaseDictionary["FeelGood_INC"] = "d4r3"
    print("...Dictionary:", edgeCaseDictionary)


if __name__ == "__main__":
    main()