def total_salary(path: str) -> tuple[int, int]:
    try:
        total = 0
        count = 0
        
        with open(path, 'r', encoding='utf-8') as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                
                _, salary_str = line.split(',')
                total += int(salary_str)
                count += 1
                
        average = total // count if count > 0 else 0
        return total, average

    except FileNotFoundError:
        print(f"Помилка: Файл за шляхом '{path}' не знайдено.")
        return 0, 0
    except (ValueError, UnicodeDecodeError):
        print("Помилка: Файл пошкоджений або має некоректний формат даних.")
        return 0, 0

