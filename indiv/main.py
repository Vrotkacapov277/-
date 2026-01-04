# Назва файлу: double_transposition_cipher.py
import random
import math

class DoubleTranspositionCipher:
    """
    Шифр подвійної перестановки.
    Використовує дві перестановки: по рядках і по стовпцях.
    """
    
    def __init__(self, row_key, col_key):
        """
        Ініціалізація шифру з ключами для рядків та стовпців.
        
        Args:
            row_key: ключ для перестановки рядків (список або рядок)
            col_key: ключ для перестановки стовпців (список або рядок)
        """
        self.row_key = self._parse_key(row_key)
        self.col_key = self._parse_key(col_key)
        self.padding_char = 'X'
        
    def _parse_key(self, key):
        """Перетворює ключ у список чисел"""
        if isinstance(key, str):
            # Для рядкового ключа: "3 1 4 2" -> [3, 1, 4, 2]
            return [int(x) for x in key.split()]
        elif isinstance(key, list):
            return key.copy()
        else:
            raise ValueError("Ключ має бути рядком або списком")
    
    def _create_grid(self, text, rows, cols):
        """Створює сітку з тексту"""
        grid = []
        index = 0
        
        for i in range(rows):
            row = []
            for j in range(cols):
                if index < len(text):
                    row.append(text[index])
                    index += 1
                else:
                    row.append(self.padding_char)
            grid.append(row)
        
        return grid
    
    def _transpose_grid(self, grid):
        """Транспонує сітку (рядки ↔ стовпці)"""
        if not grid or not grid[0]:
            return []
        
        rows = len(grid)
        cols = len(grid[0])
        
        # Перевірка що всі рядки мають однакову довжину
        if any(len(row) != cols for row in grid):
            raise ValueError("Усі рядки сітки повинні мати однакову довжину")
        
        transposed = []
        for j in range(cols):
            new_row = []
            for i in range(rows):
                new_row.append(grid[i][j])
            transposed.append(new_row)
        
        return transposed
    
    def _apply_row_permutation(self, grid, key, encrypt=True):
        """Застосовує перестановку рядків"""
        if not grid:
            return []
        
        rows = len(grid)
        cols = len(grid[0])
        
        # Перевірка ключа
        if len(key) != rows:
            raise ValueError(f"Довжина ключа рядків ({len(key)}) має дорівнювати кількості рядків ({rows})")
        
        if sorted(key) != list(range(1, rows + 1)):
            raise ValueError(f"Ключ рядків має містити всі числа від 1 до {rows}")
        
        # Створюємо нову сітку
        new_grid = [[None] * cols for _ in range(rows)]
        
        if encrypt:
            # Шифрування: переставляємо рядки згідно ключа
            for i in range(rows):
                src_row = key[i] - 1
                new_grid[i] = grid[src_row].copy()
        else:
            # Дешифрування: обернена перестановка
            for i in range(rows):
                dst_row = key[i] - 1
                new_grid[dst_row] = grid[i].copy()
        
        return new_grid
    
    def _apply_col_permutation(self, grid, key, encrypt=True):
        """Застосовує перестановку стовпців"""
        if not grid:
            return []
        
        # Транспонуємо сітку
        transposed = self._transpose_grid(grid)
        
        # Застосовуємо перестановку рядків до транспонованої сітки
        permuted = self._apply_row_permutation(transposed, key, encrypt)
        
        # Транспонуємо назад
        return self._transpose_grid(permuted)
    
    def _grid_to_text(self, grid):
        """Перетворює сітку назад у текст"""
        if not grid:
            return ""
        
        text_chars = []
        for row in grid:
            text_chars.extend(row)
        return ''.join(text_chars)
    
    def encrypt(self, text):
        """
        Шифрує текст методом подвійної перестановки.
        
        Args:
            text: текст для шифрування
            
        Returns:
            Зашифрований текст
        """
        if not text:
            return ""
        
        # Визначаємо розміри сітки
        rows = len(self.row_key)
        total_chars = len(text)
        cols = math.ceil(total_chars / rows)
        
        # Перевіряємо та корегуємо ключ стовпців
        if len(self.col_key) != cols:
            # Якщо ключ не відповідає кількості стовпців, створюємо новий
            self.col_key = list(range(1, cols + 1))
        
        # Створюємо сітку
        grid = self._create_grid(text, rows, cols)
        
        # Перша перестановка: стовпці
        grid = self._apply_col_permutation(grid, self.col_key, encrypt=True)
        
        # Друга перестановка: рядки
        grid = self._apply_row_permutation(grid, self.row_key, encrypt=True)
        
        # Конвертуємо сітку назад у текст
        encrypted_text = self._grid_to_text(grid)
        
        return encrypted_text
    
    def decrypt(self, encrypted_text):
        """
        Дешифрує текст, зашифрований методом подвійної перестановки.
        
        Args:
            encrypted_text: зашифрований текст
            
        Returns:
            Розшифрований текст
        """
        if not encrypted_text:
            return ""
        
        # Визначаємо розміри сітки
        rows = len(self.row_key)
        total_chars = len(encrypted_text)
        cols = total_chars // rows
        
        if cols * rows != total_chars:
            raise ValueError(f"Зашифрований текст має довжину {total_chars}, яка не ділиться націло на {rows}")
        
        # Перевіряємо ключ стовпців
        if len(self.col_key) != cols:
            # Якщо ключ не відповідає кількості стовпців, створюємо новий
            self.col_key = list(range(1, cols + 1))
        
        # Створюємо сітку з зашифрованого тексту
        grid = self._create_grid(encrypted_text, rows, cols)
        
        # Обернені перестановки у зворотному порядку
        # Спочатку рядки (обернена перестановка)
        grid = self._apply_row_permutation(grid, self.row_key, encrypt=False)
        
        # Потім стовпці (обернена перестановка)
        grid = self._apply_col_permutation(grid, self.col_key, encrypt=False)
        
        # Конвертуємо сітку назад у текст
        decrypted_text = self._grid_to_text(grid)
        
        # Видаляємо символи-заповнювачі з кінця
        decrypted_text = decrypted_text.rstrip(self.padding_char)
        
        return decrypted_text
    
    @staticmethod
    def generate_random_key(length):
        """Генерує випадковий ключ заданої довжини"""
        if length < 1:
            raise ValueError("Довжина ключа має бути більше 0")
        
        key = list(range(1, length + 1))
        random.shuffle(key)
        return key
    
    def visualize_process(self, text, step_by_step=False):
        """
        Візуалізує процес шифрування
        
        Args:
            text: текст для візуалізації
            step_by_step: чи показувати кожен крок
            
        Returns:
            Словник з проміжними результатами
        """
        if not text:
            return {}
        
        steps = {}
        rows = len(self.row_key)
        total_chars = len(text)
        cols = math.ceil(total_chars / rows)
        
        # Початкова сітка
        grid = self._create_grid(text, rows, cols)
        steps['original_grid'] = [row.copy() for row in grid]
        steps['original_text'] = text
        
        if step_by_step:
            print(f"\n1. Початкова сітка {rows}x{cols}:")
            for i, row in enumerate(grid):
                print(f"   Рядок {i+1}: {row}")
        
        # Перестановка стовпців
        grid = self._apply_col_permutation(grid, self.col_key, encrypt=True)
        steps['after_col_permutation'] = [row.copy() for row in grid]
        
        if step_by_step:
            print(f"\n2. Після перестановки стовпців {self.col_key}:")
            for i, row in enumerate(grid):
                print(f"   Рядок {i+1}: {row}")
        
        # Перестановка рядків
        grid = self._apply_row_permutation(grid, self.row_key, encrypt=True)
        steps['after_row_permutation'] = [row.copy() for row in grid]
        
        if step_by_step:
            print(f"\n3. Після перестановки рядків {self.row_key}:")
            for i, row in enumerate(grid):
                print(f"   Рядок {i+1}: {row}")
        
        # Фінальний текст
        encrypted_text = self._grid_to_text(grid)
        steps['encrypted_text'] = encrypted_text
        
        if step_by_step:
            print(f"\n4. Фінальний зашифрований текст: {encrypted_text}")
        
        return steps


# Приклад використання
def main():
    print("=== Шифр подвійної перестановки ===\n")
    
    # Тест 1: базовий приклад
    print("Тест 1: Базовий приклад")
    row_key = [3, 1, 4, 2]
    col_key = [2, 4, 1, 3]
    
    cipher = DoubleTranspositionCipher(row_key, col_key)
    
    original_text = "ПРИВІТСВІТ"
    print(f"Оригінальний текст: {original_text}")
    print(f"Ключ рядків: {row_key}")
    print(f"Ключ стовпців: {col_key}")
    
    encrypted = cipher.encrypt(original_text)
    print(f"Зашифрований текст: {encrypted}")
    
    decrypted = cipher.decrypt(encrypted)
    print(f"Дешифрований текст: {decrypted}")
    
    # Візуалізація
    print("\nВізуалізація процесу:")
    cipher.visualize_process(original_text, step_by_step=True)
    
    # Тест 2: англійський текст
    print("\n\nТест 2: Англійський текст")
    cipher2 = DoubleTranspositionCipher([2, 1, 3], [3, 1, 2])
    text2 = "HELLOWORLD"
    
    print(f"Текст: {text2}")
    print(f"Ключі: рядки={[2,1,3]}, стовпці={[3,1,2]}")
    
    enc2 = cipher2.encrypt(text2)
    print(f"Зашифрований: {enc2}")
    
    dec2 = cipher2.decrypt(enc2)
    print(f"Дешифрований: {dec2}")
    print(f"Коректність: {text2 == dec2}")
    
    # Тест 3: випадкові ключі
    print("\n\nТест 3: З випадковими ключами")
    random_row_key = DoubleTranspositionCipher.generate_random_key(4)
    random_col_key = DoubleTranspositionCipher.generate_random_key(4)
    
    cipher3 = DoubleTranspositionCipher(random_row_key, random_col_key)
    text3 = "КРИПТОГРАФІЯ"
    
    print(f"Текст: {text3}")
    print(f"Випадкові ключі: рядки={random_row_key}, стовпці={random_col_key}")
    
    enc3 = cipher3.encrypt(text3)
    print(f"Зашифрований: {enc3}")
    
    dec3 = cipher3.decrypt(enc3)
    print(f"Дешифрований: {dec3}")
    print(f"Коректність: {text3 == dec3}")
    
    # Тест 4: порожній текст та короткий текст
    print("\n\nТест 4: Спеціальні випадки")
    cipher4 = DoubleTranspositionCipher([1, 2], [1, 2])
    
    # Порожній текст
    empty_enc = cipher4.encrypt("")
    empty_dec = cipher4.decrypt(empty_enc)
    print(f"Порожній текст: '' -> '{empty_enc}' -> '{empty_dec}'")
    
    # Короткий текст
    short_text = "A"
    short_enc = cipher4.encrypt(short_text)
    short_dec = cipher4.decrypt(short_enc)
    print(f"Короткий текст: '{short_text}' -> '{short_enc}' -> '{short_dec}'")


if __name__ == "__main__":
    main()