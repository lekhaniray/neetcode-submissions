from typing import Dict, List

def get_dict_values(age_dict: Dict[str, int]) -> List[int]:
    list_ages = []
    for key, value in age_dict.items():
        list_ages.append(value)

    return list_ages


# do not modify below this line
print(get_dict_values({"Alice": 25, "Bob": 30, "Charlie": 35}))
print(get_dict_values({"Alice": 25, "Bob": 30, "Charlie": 35, "David": 40}))
