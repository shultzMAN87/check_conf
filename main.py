import re
from pathlib import Path


project_dir = Path('C:\\Users\\Константин\\Downloads\\конфа')

name_matches = {
    "Catalogs": "Справочники",
    "Enums": "Перечисления",
    "Reports": "Отчеты",
    "DataProcessors": "Обработки",
    "ChartsOfCharacteristicTypes": "ПланыВидовХарактеристик", 
    "InformationRegisters": "РегистрыСведений"
}

pattern1 = re.compile(r'(?:Функция|Процедура)\s+([^\s(]+)\s*\([^)]*\)\s+Экспорт')



def check_configuration():
    res_list = []
    
    conf_files_generator = project_dir.rglob('ManagerModule.bsl')

    for path_obj in conf_files_generator:
        path_parts = path_obj.relative_to(project_dir).parts
        
        name_metadata = name_matches.get(path_parts[0])
        
        if name_metadata is None:
            continue
        
        # Чтение из файла
        read_content = path_obj.read_text(encoding='utf-8')

        res2 = re.findall(pattern=pattern1, string=read_content)
        
        for item in res2:
            res_list.append({'name_def': '.'.join([name_metadata, path_parts[1], item]),
                             'file': path_obj,
                             'name_short': item
            })
    
    project_dir_common_modules = project_dir / 'CommonModules'
    conf_files_generator = project_dir_common_modules.rglob('Module.bsl')

    for path_obj in conf_files_generator:
        path_parts = path_obj.relative_to(project_dir).parts
        
        # Чтение из файла
        read_content = path_obj.read_text(encoding='utf-8')

        res2 = re.findall(pattern=pattern1, string=read_content)
        
        for item in res2:
            res_list.append({'name_def': '.'.join([path_parts[1], item]),
                             'file': path_obj,
                             'name_short': item
            })
    
    all_modules = project_dir.rglob('*.bsl')
    for path_obj in all_modules:     
        # Чтение из файла
        read_content = path_obj.read_text(encoding='utf-8')

        for i in range(len(res_list) - 1, -1, -1):
            if res_list[i]['file'] == path_obj:
                pattern2 = r'\b{}\b(?!\s*\([^)]*\)\s+Экспорт)'.format(res_list[i]['name_short'])
                if re.search(pattern=pattern2, string=read_content):
                    res_list.pop(i)
            else:
                if read_content.find(res_list[i]['name_def']) != -1:
                    res_list.pop(i)
                    
    for i, item in enumerate(res_list):
        print(i, item['name_def'])             


if __name__ == '__main__':
    check_configuration()