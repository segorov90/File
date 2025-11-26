import os


def merge_files(output_filename, input_filenames):

    f_info = []

    for filename in input_filenames:
        with open(filename, 'r', encoding='utf-8') as file:
            lines = file.readlines()
            f_info.append({
                'name': filename,
                'line_count': len(lines),
                'content': lines
            })


    f_info.sort(key=lambda x: x['line_count'])


    with open(output_filename, 'w', encoding='utf-8') as output_file:
        for file_info in f_info:

            output_file.write(file_info['name'] + '\n')
            output_file.write(str(file_info['line_count']) + '\n')


            for line in file_info['content']:
                output_file.write(line)

    print(f"Файлы успешно объединены в {output_filename}")


files_to_merge = ['1.txt', '2.txt', '3.txt']


existing_files = []
for file in files_to_merge:
    if os.path.exists(file):
        existing_files.append(file)
    else:
        print(f"Предупреждение: файл {file} не найден")

if existing_files:
    merge_files('result.txt', existing_files)
else:
    print("Нет файлов для объединения")