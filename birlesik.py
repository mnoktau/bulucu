import random
import numpy as np
from datetime import datetime
import time

# Programın başlangıç zamanını kaydet
start_time = time.time()
sayac = 0

def rastgele_sayi_sirala():
    sayilar = list(range(1, 10))
    random.shuffle(sayilar)
    return sayilar

def check_position_intersection(positions):
    asc_order = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    desc_order = [9, 8, 7, 6, 5, 4, 3, 2, 1]
    intersections = []
    for i, pos in enumerate(positions):
        if pos == asc_order[i] or pos == desc_order[i]:
            intersections.append(pos)
    if len(intersections) == 1:
        return intersections[0]
    return None

n = 9

def ana_bulucu():
    arr = ["0", "2", "8", "84", "1", "9", "7", "16", "93", "99", "3", "75", "10"]
    while True:
        random_number = random.choice(arr)
        if random_number == "0":
            return bulucu_ilk_sayi()

def bulucu_ilk_sayi():
    arr = ["0", "2", "8", "84", "1", "9", "7", "16", "93", "99", "3", "75", "10"]
    birA = random.choice(arr)
    return birA, bulucu_ikinci_sayi(birA)

def bulucu_ikinci_sayi(birA):
    arr = ["0", "2", "8", "84", "1", "9", "7", "16", "93", "99", "3", "75", "10"]
    sayar = 0
    ulasici = []
    while True:
        random_number2 = random.choice(arr)
        if random_number2 == "0" and sayar == 0:
            kontrol_sayi = random.choice(arr)
            if kontrol_sayi == "0":
                return "0"
            else:
                sayar += 1
                ulasici.append(kontrol_sayi)
                continue
        elif random_number2 == "0" and sayar != 0:
            birB = ulasici[sayar - 1]
            return birB
        else:
            sayar += 1
            ulasici.append(random_number2)

def transform_number(number, user_input, transformations):
    original = number
    if number == "0":
        result = f"{user_input}{user_input}"
        transformations.append((original, result))
        return result, True
    elif number == "10":
        result = f"{10}{user_input}"
        transformations.append((original, result))
        return result, True
    elif number in ["2", "8", "1", "9", "7", "3"]:
        result = f"{user_input}{number}"
        transformations.append((original, result))
        return result, True
    return number, False

def print_first_n_digits(user_input, n):
    arr = ["0", "2", "8", "84", "1", "9", "7", "16", "93", "99", "3", "75", "10"]
    results = []    
    transformations = []
    raw_results = []
    both_transformed_indices = []
    for i in range(5):
        result = ana_bulucu()
        if result:
            if i < 4:
                raw_results.append((result[0], result[1]))
                birA_transformed, birA_transformed_flag = transform_number(result[0], user_input, transformations)
                birB_transformed, birB_transformed_flag = transform_number(result[1], user_input, transformations)
                results.append((birA_transformed, birB_transformed))
                if birA_transformed_flag and birB_transformed_flag:
                    both_transformed_indices.append(i + 1)
            else:
                raw_results.append((result[0], None))
                birA_transformed, birA_transformed_flag = transform_number(result[0], user_input, transformations)
                results.append((birA_transformed, None))
                if birA_transformed_flag:
                    both_transformed_indices.append(i + 1)
    flat_results = [item for tup in results for item in tup if item is not None]
    first_n_elements = flat_results[:n]
    flat_raw_values = [item for tup in raw_results for item in tup if item is not None]
    raw_numbers = []
    for element in flat_raw_values:
        try:
            raw_numbers.append(float(element))
        except ValueError:
            raw_numbers.append(float(element[0]))
    toplam_raw = sum(raw_numbers)
    raw_yuzdeler = [(sayi / toplam_raw) * 100 if toplam_raw > 0 else 0.0 for sayi in raw_numbers]
    return first_n_elements, transformations, raw_results, results, raw_yuzdeler

def format_refere_number(num):
    num = round(num, 2)
    birler = int(num) % 10
    onda_birler = int((num * 10) % 10)
    yuzde_birler = int((num * 100) % 10)
    return f"{birler}.{onda_birler}{yuzde_birler}"

def count_digits_in_refere_sorted(refere_sorted):
    digit_counts = {str(i): 0 for i in range(10)}
    for num in refere_sorted:
        num_str = format_refere_number(num)
        digits = num_str.replace(".", "")
        for digit in digits:
            digit_counts[digit] += 1
    return digit_counts

def hesapla_yuzde(oranlar):
    oranlar = np.array([float(oran) for oran in oranlar])
    ters_oranlar = np.array([0.0 if oran == 0 else 1.0 / oran for oran in oranlar])
    if ters_oranlar.sum() > 0:
        yuzdeler = (ters_oranlar / ters_oranlar.sum()) * 100
    else:
        yuzdeler = np.array([100.0 / len(oranlar) if oran != 0 else 0.0 for oran in oranlar])
    return yuzdeler

def create_referelik(sorted_raw_numbers):
    referelik_digits = []
    digit_sources = []
    for num in sorted_raw_numbers:
        num_str = str(int(num)) if num == int(num) else str(num)
        if num_str == "0":
            continue
        elif num_str == "10":
            referelik_digits.append("1")
            digit_sources.append(("10", len(referelik_digits) - 1))
        else:
            for digit in num_str:
                referelik_digits.append(digit)
                digit_sources.append((num_str, len(referelik_digits) - 1))
    referelik = "".join(referelik_digits)
    return referelik, digit_sources

def check_referelik_positions(referelik, raw_numbers, digit_sources):
    asc_pattern = "123456789" * 2
    desc_pattern = "987654321" * 2
    matches = []
    double_digit_numbers = ["16", "84", "93", "99", "75"]
    processed_numbers = set()
    processed_positions = set()

    for i, digit in enumerate(referelik):
        source_num, _ = digit_sources[i]
        asc_forward_pos = (i % 9) + 1
        asc_backward_pos = (len(referelik) - 1 - i) % 9 + 1
        desc_forward_pos = 10 - ((i % 9) + 1)
        desc_backward_pos = 10 - ((len(referelik) - 1 - i) % 9 + 1)

        for j, raw_num in enumerate(raw_numbers):
            raw_num_str = str(int(raw_num)) if raw_num == int(raw_num) else str(raw_num)
            if raw_num_str == source_num and raw_num_str not in processed_numbers and (j + 1) not in processed_positions:
                raw_pos = j + 1
                if raw_pos == asc_forward_pos:
                    matches.append((source_num, raw_pos, asc_pattern[i % 9], f"Başlangıç (Artan sıralama)"))
                    processed_numbers.add(source_num)
                    processed_positions.add(raw_pos)
                    break
                if raw_pos == asc_backward_pos:
                    matches.append((source_num, raw_pos, asc_pattern[(len(referelik) - 1 - i) % 9], f"Sondan (Artan sıralama)"))
                    processed_numbers.add(source_num)
                    processed_positions.add(raw_pos)
                    break
                if raw_pos == desc_forward_pos:
                    matches.append((source_num, raw_pos, desc_pattern[i % 9], f"Başlangıç (Azalan sıralama)"))
                    processed_numbers.add(source_num)
                    processed_positions.add(raw_pos)
                    break
                if raw_pos == desc_backward_pos:
                    matches.append((source_num, raw_pos, desc_pattern[8 - ((len(referelik) - 1 - i) % 9)], f"Sondan (Azalan sıralama)"))
                    processed_numbers.add(source_num)
                    processed_positions.add(raw_pos)
                    break
    return matches

def calculate_value_position_percentages_sorted(sorted_raw_numbers):
    position_rules = {
        '1': [5],
        '2': [2, 8],
        '3': [5],
        '7': [2, 3, 7, 8],
        '8': [2, 3, 7, 8],
        '9': [3, 4, 6, 7],
        '10': [1, 2, 8, 9],
        '16': [1, 2, 8, 9],
        '75': [2, 3, 4, 6, 7, 8],
        '84': [3, 4, 5, 6, 7],
        '93': [1, 2, 3, 7, 8, 9],
        '99': [3, 4, 5, 6, 7]
    }
    
    value_percentages = {}
    for i, num in enumerate(sorted_raw_numbers):
        num_str = str(int(num)) if num == int(num) else str(num)
        total_possible_positions = 0
        valid_positions_count = 0
        
        current_position = i + 1
        if num_str in position_rules:
            valid_positions = position_rules[num_str]
            total_possible_positions = len(valid_positions)
            if current_position in valid_positions:
                valid_positions_count += 1
        else:
            for digit in num_str:
                if digit in position_rules:
                    valid_positions = position_rules[digit]
                    total_possible_positions += len(valid_positions)
                    if current_position in valid_positions:
                        valid_positions_count += 1
        
        if total_possible_positions > 0:
            percentage = (valid_positions_count / total_possible_positions) * 100
        else:
            percentage = 0.0
        value_percentages[num_str] = percentage
    
    return value_percentages

def calculate_value_position_percentages(raw_numbers):
    position_rules = {
        '0': [1, 9],
        '1': [1, 5, 9],
        '2': [1, 9],
        '3': [4, 6],
        '7': [2, 3, 7, 8],
        '8': [2, 8],
        '9': [4, 6],
        '10': [1, 9],
        '16': [1, 9],
        '75': [2, 3, 7, 8],
        '84': [3, 4, 6, 7],
        '93': [2,3,7,8],
        '99': [4,5,6]
    }
    
    value_percentages = {}
    for i, num in enumerate(raw_numbers):
        num_str = str(int(num)) if num == int(num) else str(num)
        total_possible_positions = 0
        valid_positions_count = 0
        
        current_position = i + 1
        if num_str in position_rules:
            valid_positions = position_rules[num_str]
            total_possible_positions = len(valid_positions)
            if current_position in valid_positions:
                valid_positions_count += 1
        else:
            for digit in num_str:
                if digit in position_rules:
                    valid_positions = position_rules[digit]
                    total_possible_positions += len(valid_positions)
                    if current_position in valid_positions:
                        valid_positions_count += 1
        
        if total_possible_positions > 0:
            percentage = (valid_positions_count / total_possible_positions) * 100
        else:
            percentage = 0.0
        value_percentages[num_str] = percentage
    
    return value_percentages

def analyze_positions(numbers):
    left_count_numbers = ["0", "2", "8", "84", "1", "9"]
    right_count_numbers = ["7", "16", "93", "99", "3", "75", "10"]
    total_count = len(numbers)
    positions = []
    
    for i, num in enumerate(numbers):
        num_str = str(int(num)) if num == int(num) else str(num)
        pos = i + 1
        if num_str in left_count_numbers:
            positions.append(pos)  # Soldan pozisyon
        elif num_str in right_count_numbers:
            positions.append(total_count - pos + 1)  # Sağdan pozisyon
        else:
            positions.append(pos)  # Tanımlı kural yoksa soldan pozisyon
    
    return positions

def analyze_neighbors(numbers, value_percentages, label):
    left_count_numbers = ["0", "2", "8", "84", "1", "9"]
    right_count_numbers = ["7", "16", "93", "99", "3", "75", "10"]
    print(f"\n{label} Yüzdesi 0'dan Büyük Olan Değerlerin Sol ve Sağ Analizi:")
    found = False
    total_count = len(numbers)
    
    for num_str, percentage in value_percentages.items():
        if percentage > 0:
            found = True
            num = float(num_str)
            try:
                idx = numbers.index(num)
                print(f"\nYüzdesi 0'dan büyük olan değer: {num_str} (%{percentage:.2f})")
                
                # Hedef değerin pozisyonu
                target_pos = idx + 1
                if num_str in left_count_numbers:
                    pos_label = f"Soldan Pozisyon: {target_pos}"
                elif num_str in right_count_numbers:
                    pos_label = f"Sağdan Pozisyon: {total_count - target_pos + 1}"
                else:
                    pos_label = f"Pozisyon: {target_pos} (Tanımlı pozisyon kuralı yok)"
                print(f"Hedef değer: {num_str}, {pos_label}")
                
                # Sol komşu
                if idx > 0:
                    left_num = numbers[idx - 1]
                    left_num_str = str(int(left_num)) if left_num == int(left_num) else str(left_num)
                    left_pos = idx
                    if left_num_str in left_count_numbers:
                        print(f"Sol komşu: {left_num_str}, Soldan Pozisyon: {left_pos}")
                    elif left_num_str in right_count_numbers:
                        print(f"Sol komşu: {left_num_str}, Sağdan Pozisyon: {total_count - left_pos + 1}")
                    else:
                        print(f"Sol komşu: {left_num_str}, (Tanımlı pozisyon kuralı yok)")
                else:
                    if len(numbers) >= 9:
                        left_num = numbers[8]
                        left_num_str = str(int(left_num)) if left_num == int(left_num) else str(left_num)
                        left_pos = 9
                        if left_num_str in left_count_numbers:
                            print(f"Sol komşu: {left_num_str} (9. pozisyon), Soldan Pozisyon: {left_pos}")
                        elif left_num_str in right_count_numbers:
                            print(f"Sol komşu: {left_num_str} (9. pozisyon), Sağdan Pozisyon: {total_count - left_pos + 1}")
                        else:
                            print(f"Sol komşu: {left_num_str} (9. pozisyon), (Tanımlı pozisyon kuralı yok)")
                    else:
                        left_num = None
                        left_pos = None
                        print("Sol komşu: Yok (Dizi 9. pozisyona sahip değil)")
                
                # Sağ komşu
                if idx < len(numbers) - 1:
                    right_num = numbers[idx + 1]
                    right_num_str = str(int(right_num)) if right_num == int(right_num) else str(right_num)
                    right_pos = idx + 2
                    if right_num_str in left_count_numbers:
                        print(f"Sağ komşu: {right_num_str}, Soldan Pozisyon: {right_pos}")
                    elif right_num_str in right_count_numbers:
                        print(f"Sağ komşu: {right_num_str}, Sağdan Pozisyon: {total_count - right_pos + 1}")
                    else:
                        print(f"Sağ komşu: {right_num_str}, (Tanımlı pozisyon kuralı yok)")
                else:
                    if len(numbers) >= 1:
                        right_num = numbers[0]
                        right_num_str = str(int(right_num)) if right_num == int(right_num) else str(right_num)
                        right_pos = 1
                        if right_num_str in left_count_numbers:
                            print(f"Sağ komşu: {right_num_str} (1. pozisyon), Soldan Pozisyon: {right_pos}")
                        elif right_num_str in right_count_numbers:
                            print(f"Sağ komşu: {right_num_str} (1. pozisyon), Sağdan Pozisyon: {total_count - right_pos + 1}")
                        else:
                            print(f"Sağ komşu: {right_num_str} (1. pozisyon), (Tanımlı pozisyon kuralı yok)")
                    else:
                        right_num = None
                        right_pos = None
                        print("Sağ komşu: Yok (Dizi 1. pozisyona sahip değil)")
                
                neighbor_positions = [target_pos]
                if left_pos is not None:
                    neighbor_positions.append(left_pos)
                if right_pos is not None:
                    neighbor_positions.append(right_pos)
                if len(neighbor_positions) > 1:
                    sorted_positions = sorted(neighbor_positions)
                    median_index = len(sorted_positions) // 2
                    median_position = sorted_positions[median_index]
                    print(f"Komşular ve hedef değer pozisyonları ({neighbor_positions}): Ortanca Pozisyon = {median_position}")
                else:
                    print(f"Komşular ve hedef değer pozisyonları: Yeterli komşu yok, sadece pozisyon {target_pos} var")
            except ValueError:
                print(f"Değer {num_str} dizide bulunamadı.")
    if not found:
        print("Yüzdesi 0'dan büyük olan değer bulunamadı.")

def find_median_for_positions(numbers, positions):
    valid_positions = []
    for pos in positions:
        if pos - 1 < len(numbers):
            valid_positions.append(pos)
    if valid_positions:
        sorted_positions = sorted(valid_positions)
        n = len(sorted_positions)
        if n % 2 == 0:
            return (sorted_positions[n//2 - 1] + sorted_positions[n//2]) / 2
        else:
            return sorted_positions[n//2]
    return None

def get_middle_value(triplet):
    """Üçlü bir listedeki sayıları sıralayıp ortadaki sayıyı döndürür."""
    sorted_triplet = sorted(triplet)
    return sorted_triplet[1]

def create_9x3_matrix(values):
    """9 değerden 9x3 matris oluşturur."""
    middle_values = []
    for i in range(9):
        triplet = [values[i], values[(i + 1) % 9], values[(i + 2) % 9]]
        middle_values.append(get_middle_value(triplet))
    
    schema = [
        [7, 8, 0],  # 8-9-1
        [8, 0, 1],  # 9-1-2
        [0, 1, 2],  # 1-2-3
        [1, 2, 3],  # 2-3-4
        [2, 3, 4],  # 3-4-5
        [3, 4, 5],  # 4-5-6
        [4, 5, 6],  # 5-6-7
        [5, 6, 7],  # 6-7-8
        [6, 7, 8]   # 7-8-9
    ]
    
    matrix = []
    for row_indices in schema:
        row = [middle_values[i] for i in row_indices]
        matrix.append(row)
    
    return matrix

def print_matrix(matrix):
    """9x3 matrisi düzgün bir şekilde yazdırır."""
    print("\nSonuç Matrisi (9x3):")
    for row in matrix:
        print(" ".join(map(str, row)))

while True:
    sayac = sayac + 1
    temp_user_input = random.randint(1, 9)
    first_n_elements, _, raw_results, _, raw_yuzdeler = print_first_n_digits(temp_user_input, n)
    try:
        first_element = first_n_elements[0]
        first_element_int = int(first_element)
        user_input = first_element_int % 10
    except (ValueError, IndexError):
        continue
    if user_input == 0:
        continue
    first_n_elements, transformations, raw_results, results, raw_yuzdeler = print_first_n_digits(user_input, n)
    try:
        final_first_element = first_n_elements[0]
        final_first_element_int = int(final_first_element)
        final_first_digit = final_first_element_int % 10
        if final_first_digit != user_input:
            continue
    except (ValueError, IndexError):
        continue
    if len(raw_results) != 5 or any(len(tup) != 2 for tup in raw_results) or raw_results[-1][1] is not None:
        continue
    flat_raw_values = [item for tup in raw_results for item in tup if item is not None]
    non_zero_raw_values = [x for x in flat_raw_values if x != "0"]
    unique_non_zero_raw_values = set(non_zero_raw_values)
    unique_elements = set(first_n_elements)
    if len(unique_non_zero_raw_values) == len(non_zero_raw_values) and len(unique_elements) == len(first_n_elements):
        raw_numbers = []
        for val in flat_raw_values:
            try:
                raw_numbers.append(float(val))
            except ValueError:
                raw_numbers.append(float(val[0]))
        sorted_raw_numbers = sorted(raw_numbers)
        print("Raw Results Analizi:")
        print(f"Raw Results (sıralanmamış): {raw_numbers}")
        print(f"Raw Results (küçükten büyüğe sıralı): {sorted_raw_numbers}")
        
        # Pozisyonları hesapla
        positions = analyze_positions(raw_numbers)
        print("\nSıralanmamış Raw Results Pozisyon Analizi:")
        for i, (num, pos) in enumerate(zip(raw_numbers, positions)):
            num_str = str(int(num)) if num == int(num) else str(num)
            print(f"Değer: {num_str}, Pozisyon: {pos}")
        
        # Pozisyonları kullanarak 9x3 matris oluştur
        matrix = create_9x3_matrix(positions)
        print_matrix(matrix)
        
        
        
        value_percentages = calculate_value_position_percentages_sorted(sorted_raw_numbers)
        #print("\nDeğerlerin Belirtilen Pozisyonlara Göre Yüzdeleri (Sıralı):")
        for num, percentage in value_percentages.items():
            #print(f"Değer {num}: {percentage:.2f}%")
        #analyze_neighbors(sorted_raw_numbers, value_percentages, "Sıralı Raw Results")
        
        #value_percentages2 = calculate_value_position_percentages(raw_numbers)
        #print("\nDeğerlerin Belirtilen Pozisyonlara Göre Yüzdeleri (Sırasız):")
        #for num, percentage in value_percentages2.items():
        #    print(f"Değer {num}: {percentage:.2f}%")
        #analyze_neighbors(raw_numbers, value_percentages2, "Sıralanmamış Raw Results")
        
        #referelik, digit_sources = create_referelik(sorted_raw_numbers)
        #print(f"\nReferelik: {referelik}")
        
        #positions = []
        #for i, num in enumerate(raw_numbers):
            num_str = str(int(num)) if num == int(num) else str(num)
            positions.append((num_str, i + 1))
        asc_order = [1, 2, 3, 4, 5, 6, 7, 8, 9]
        desc_order = [9, 8, 7, 6, 5, 4, 3, 2, 1]
        position_matches = []
        #   for num, pos in positions:
        #       if int(num) in asc_order and asc_order[pos - 1] == int(num):
        #           position_matches.append((num, pos, "Artan sıralama"))
        #       if int(num) in desc_order and desc_order[pos - 1] == int(num):
        #           position_matches.append((num, pos, "Azalan sıralama"))
        #print("\nRaw Results Pozisyon Eşleşmeleri:")
        #if position_matches:
        #    for num, pos, order_type in position_matches:
        #        print(f"Değer: {num}, Pozisyon: {pos}, Eşleşme: {order_type}")
        #else:
        #    print("Pozisyon eşleşmesi bulunamadı.")
        
        #referelik_matches = check_referelik_positions(referelik, raw_numbers, digit_sources)
        #print("\nReferelik Pozisyon Eşleşmeleri:")
        #if referelik_matches:
        #    for num, pos, matched_value, direction in referelik_matches:
        #        print(f"Değer: {num}, Pozisyon: {pos}, Eşleştiği Değer: {matched_value}, Yön: {direction}")
        #else:
        #    print("Referelik için pozisyon eşleşmesi bulunamadı.")
        
        if len(sorted_raw_numbers) >= 5:
            fifth_value = sorted_raw_numbers[4]
            print(f"\n5. değer: {fifth_value}")
            arr = ["0", "2", "8", "84", "1", "9", "7", "16", "93", "99", "3", "75", "10"]
            symmetric_positions = []
            non_symmetric_positions = []
            try:
                fifth_index = arr.index(str(fifth_value))
            except ValueError:
                fifth_index = None
            symmetric_values = []
            if fifth_index is not None:
                for i in range(1, 8):
                    left_index = fifth_index - i
                    right_index = fifth_index + i
                    if left_index >= 0:
                        left_value = arr[left_index]
                        if left_value != str(fifth_value):
                            symmetric_values.append((left_value, -i))
                    if right_index < len(arr):
                        right_value = arr[right_index]
                        if right_value != str(fifth_value):
                            symmetric_values.append((right_value, i))
            for val, offset in symmetric_values:
                if float(val) in raw_numbers:
                    val_pos = [i + 1 for i, x in enumerate(raw_numbers) if x == float(val)]
                    symmetric_positions.append((val, val_pos, offset))
            for val in arr:
                if float(val) in raw_numbers and val != str(fifth_value) and val not in [v[0] for v in symmetric_values]:
                    val_pos = [i + 1 for i, x in enumerate(raw_numbers) if x == float(val)]
                    non_symmetric_positions.append((val, val_pos))
            
            position_groups = [
                ([9, 1, 2], "9.-1.-2. pozisyonlar"),
                ([1, 2, 3], "1.-2.-3. pozisyonlar"),
                ([2, 3, 4], "2.-3.-4. pozisyonlar"),
                ([3, 4, 5], "3.-4.-5. pozisyonlar"),
                ([4, 5, 6], "4.-5.-6. pozisyonlar"),
                ([5, 6, 7], "5.-6.-7. pozisyonlar"),
                ([6, 7, 8], "6.-7.-8. pozisyonlar"),
                ([7, 8, 9], "7.-8.-9. pozisyonlar"),
                ([8, 9, 1], "8.-9.-1. pozisyonlar")
            ]
            #print("\nPozisyon Grupları için Ortanca Pozisyonlar:")
            for positions, label in position_groups:
                median = find_median_for_positions(raw_numbers, positions)
                #if median is not None:
                    #print(f"{label}: Ortanca Pozisyon = {median}")
                #else:
                    #print(f"{label}: Geçerli pozisyon bulunamadı.")
            
        rastgele_sayi2 = random.randint(1, 5)
        valid_values = [7, 8, 9, "10", "16"]
        while True:
            if fifth_value in sorted_raw_numbers:
                fifth_value_index_sorted = sorted_raw_numbers.index(fifth_value)
                target_value = float(valid_values[rastgele_sayi2 - 1])
                side = None
                left_pos_sorted = fifth_value_index_sorted - 1
                right_pos_sorted = fifth_value_index_sorted + 1
                if left_pos_sorted >= 0 and sorted_raw_numbers[left_pos_sorted] == target_value:
                    side = "Sol"
                elif right_pos_sorted < len(sorted_raw_numbers) and sorted_raw_numbers[right_pos_sorted] == target_value:
                    side = "Sağ"
                if side is not None:
                    target_positions = [3, 6] if side == "Sol" else [4, 7]
                    target_values = []
                    for pos in target_positions:
                        pos_index = pos - 1
                        if pos_index < len(sorted_raw_numbers):
                            target_values.append(sorted_raw_numbers[pos_index])
                    #print(f"\nEklenen Analiz: rastgele_sayi2 7,8,9,10,16 = {rastgele_sayi2}")
                    #print(f"5. Değer: {fifth_value} ({side}, 1 pozisyon ötede)")
                    #print(f"Kontrol Edilen Değer: {target_value}")
                    #print(f"Hedef Değerler: {target_values}")
                    for val in target_values:
                        sorted_positions = [i + 1 for i, x in enumerate(sorted_raw_numbers) if x == val]
                        raw_positions = [i + 1 for i, x in enumerate(raw_numbers) if x == float(val)]
                        val_str = str(int(val)) if val == int(val) else str(val)
                        if val_str in arr:
                            val_index = arr.index(val_str)
                            seven_index = arr.index("7")
                            if val_index > seven_index:
                                position_relative_to_seven = f"Sağda, {val_index - seven_index} pozisyon ötede"
                            elif val_index < seven_index:
                                position_relative_to_seven = f"Solda, {seven_index - val_index} pozisyon ötede"
                            else:
                                position_relative_to_seven = "7 ile aynı pozisyonda"
                        else:
                            position_relative_to_seven = "Değer arr dizisinde bulunamadı (Hata!)"
                        #print(f"Değer: {val}")
                        #print(f"Raw Results içinde Pozisyonlar: {raw_positions if raw_positions else 'Bulunamadı'}")
                        #print(f"7'ye Göre Konum: {position_relative_to_seven}")
                    break
                else:
                    rastgele_sayi2 = random.randint(1, 5)
                    continue
            else:
                break
        break