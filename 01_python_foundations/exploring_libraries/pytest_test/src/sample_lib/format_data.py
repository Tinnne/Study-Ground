""" """


def format_data_for_display(people):
    list = []
    for person in people:
        list.append(f"{person.get('given_name')} {person.get('family_name')}: {person.get('title')}")
    return list


def format_data_for_excel(people):
    str = "given,family,title\n"
    for person in people:
        str = str + (f"{person.get('given_name')},{person.get('family_name')},{person.get('title')}\n")
    return str
