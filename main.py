from pprint import pprint
# читаем адресную книгу в формате CSV в список contacts_list
import csv
import re

with open("phonebook_raw.csv", encoding="utf-8") as f:
  rows = csv.reader(f, delimiter=",")
  contacts_list = list(rows)
# pprint(contacts_list)


# TODO 1: выполните пункты 1-3 ДЗ
def split_names(data:list) -> list:
  new_list = []
  names_set = {}

  new_list.append(data[0])
  for line in data[1:]:
    space_num = (line[0]).count(" ")
    if space_num == 2:
      full_name = (line[0]).split(" ")
    elif space_num == 1:
      full_name = (line[0]).split(" ") + [line[3]]
    elif space_num == 0 and (line[1]).count(" ") == 1:
      full_name = [line[0]] + (line[1]).split(" ")
    else:
      full_name = line[:3]

    key = tuple(full_name[:2])
    full_row = full_name + line[3:]
    if key not in names_set:
      names_set[key] = len(new_list)
      new_list.append(full_row)
    else:
      existing_row = new_list[names_set[key]]
      for i in range(len(existing_row)):
        if existing_row[i] == "" and full_row[i]:
          existing_row[i] = full_row[i]
  return new_list

new_list = split_names(contacts_list)
pattern = re.compile(r"\+?(7|8)\s?\(?(\d{3})\)?[-|\s]?(\d{3})-?(\d{2})-?(\d{2})((\s?)\(?(доб.) (\d{4})\)?)?")
substr_pattern = r'+7(\2)\3-\4-\5\7\8\9'

phone_index = 5
for line in new_list[1:]:
  line[phone_index] = pattern.sub(substr_pattern, line[phone_index])

# TODO 2: сохраните получившиеся данные в другой файл
# код для записи файла в формате CSV
with open("phonebook.csv", "w", encoding="utf-8") as f:
  datawriter = csv.writer(f, delimiter=',')
  datawriter.writerows(new_list)