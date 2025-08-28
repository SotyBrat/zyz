


# 1. Открыть файл и считать ссылки в список
#
# 2. Посмотреть наличие одинаковых ссылок с допустимым отличием "!"
#
# 3. Одинаковые ссылки перемещаем в «Совпадающие ссылки.txt»
#
# 4. Несовпадающие ссылки перемещаем в «Несовпадающие ссылки.txt»


def read_links(file_name):

    with open(file_name,"r") as f:
        return set(f.read().splitlines())

def find_links(file1, file2):
    links = set()
    for i in file1:
        if i in file2 or i.rstrip("!") in file2:
            links.add(i)


    for i in file2:
        if i in file1 and  i.rstrip("!") not in file1:
            links.add(i)


    links2 = set()
    for i in file1:
        if i not in file2:
            links2.add(i)
    return links,links2

file1 = read_links("Ссылки1.txt")
file2 = read_links("Ссылки2.txt")
match_links,non_match_links = find_links(file1, file2)

def save_information(file_names, information):
    with open(file_names, "w") as  f:
        f.write('\n'.join(information))

save_information('Совпадающие ссылки.txt', match_links)
save_information('Несовпадающие ссылки.txt', non_match_links)





# выучить наизусть проект!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
# выучить наизусть проект!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
# выучить наизусть проект!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

