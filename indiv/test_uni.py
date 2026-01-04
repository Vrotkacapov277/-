# Назва файлу: test_double_transposition.py
import unittest
from main import DoubleTranspositionCipher

class TestDoubleTranspositionCipher(unittest.TestCase):
    
    def setUp(self):
        """Налаштування тестів"""
        self.row_key = [3, 1, 4, 2]
        self.col_key = [2, 4, 1, 3]
        self.cipher = DoubleTranspositionCipher(self.row_key, self.col_key)
    
    def test_encrypt_decrypt_basic(self):
        """Базовий тест шифрування та дешифрування"""
        text = "HELLOWORLD"
        encrypted = self.cipher.encrypt(text)
        decrypted = self.cipher.decrypt(encrypted)
        self.assertEqual(text, decrypted)
    
    def test_encrypt_decrypt_ukrainian(self):
        """Тест з українським текстом"""
        text = "ПРИВІТУКРАЇНА"
        encrypted = self.cipher.encrypt(text)
        decrypted = self.cipher.decrypt(encrypted)
        self.assertEqual(text, decrypted)
    
    def test_encrypt_decrypt_with_spaces(self):
        """Тест з пробілами"""
        text = "HELLO WORLD"
        encrypted = self.cipher.encrypt(text)
        decrypted = self.cipher.decrypt(encrypted)
        self.assertEqual(text, decrypted)
    
    def test_encrypt_decrypt_special_chars(self):
        """Тест зі спеціальними символами"""
        text = "TEST!@#$%123"
        encrypted = self.cipher.encrypt(text)
        decrypted = self.cipher.decrypt(encrypted)
        self.assertEqual(text, decrypted)
    
    def test_empty_string(self):
        """Тест з порожнім рядком"""
        text = ""
        encrypted = self.cipher.encrypt(text)
        decrypted = self.cipher.decrypt(encrypted)
        self.assertEqual(text, decrypted)
    
    def test_short_text(self):
        """Тест з коротким текстом"""
        text = "AB"
        encrypted = self.cipher.encrypt(text)
        decrypted = self.cipher.decrypt(encrypted)
        self.assertEqual(text, decrypted)
    
    def test_long_text(self):
        """Тест з довгим текстом"""
        text = "Це" * 20  # 40 символів
        encrypted = self.cipher.encrypt(text)
        decrypted = self.cipher.decrypt(encrypted)
        self.assertEqual(text, decrypted)
    
    def test_different_keys_formats(self):
        """Тест з різними форматами ключів"""
        # Рядкові ключі
        cipher1 = DoubleTranspositionCipher("3 1 4 2", "2 4 1 3")
        
        # Спискові ключі
        cipher2 = DoubleTranspositionCipher([3, 1, 4, 2], [2, 4, 1, 3])
        
        text = "TESTMESSAGE"
        enc1 = cipher1.encrypt(text)
        enc2 = cipher2.encrypt(text)
        
        self.assertEqual(enc1, enc2)
        
        # Перевірка дешифрування
        dec1 = cipher1.decrypt(enc1)
        dec2 = cipher2.decrypt(enc2)
        self.assertEqual(dec1, text)
        self.assertEqual(dec2, text)
    
    def test_key_generation(self):
        """Тест генерації випадкових ключів"""
        key_length = 5
        random_key = DoubleTranspositionCipher.generate_random_key(key_length)
        
        # Перевіряємо що ключ має правильну довжину
        self.assertEqual(len(random_key), key_length)
        
        # Перевіряємо що ключ містить усі числа від 1 до length
        self.assertEqual(sorted(random_key), list(range(1, key_length + 1)))
    
    def test_grid_creation(self):
        """Тест створення сітки"""
        text = "ABCDEFGHIJ"
        rows = 3
        cols = 4
        
        grid = self.cipher._create_grid(text, rows, cols)
        
        # Перевіряємо розміри сітки
        self.assertEqual(len(grid), rows)
        self.assertEqual(len(grid[0]), cols)
        
        # Перевіряємо заповнення
        flat_grid = [cell for row in grid for cell in row]
        self.assertEqual(''.join(flat_grid[:len(text)]), text)
    
    def test_row_permutation(self):
        """Тест перестановки рядків"""
        grid = [
            ['A', 'B', 'C'],
            ['D', 'E', 'F'],
            ['G', 'H', 'I']
        ]
        
        key = [2, 3, 1]
        
        # Шифрування
        encrypted_grid = self.cipher._apply_row_permutation(grid, key, encrypt=True)
        expected_encrypted = [
            ['D', 'E', 'F'],  # Рядок 2 стає рядком 1
            ['G', 'H', 'I'],  # Рядок 3 стає рядком 2
            ['A', 'B', 'C']   # Рядок 1 стає рядком 3
        ]
        self.assertEqual(encrypted_grid, expected_encrypted)
        
        # Дешифрування
        decrypted_grid = self.cipher._apply_row_permutation(encrypted_grid, key, encrypt=False)
        self.assertEqual(decrypted_grid, grid)
    
    def test_col_permutation(self):
        """Тест перестановки стовпців"""
        grid = [
            ['A', 'B', 'C', 'D'],
            ['E', 'F', 'G', 'H']
        ]
        
        key = [3, 1, 4, 2]
        
        # Шифрування
        encrypted_grid = self.cipher._apply_col_permutation(grid, key, encrypt=True)
        
        # Дешифрування
        decrypted_grid = self.cipher._apply_col_permutation(encrypted_grid, key, encrypt=False)
        self.assertEqual(decrypted_grid, grid)
    
    def test_transpose_grid(self):
        """Тест транспонування сітки"""
        grid = [
            ['A', 'B', 'C'],
            ['D', 'E', 'F']
        ]
        
        transposed = self.cipher._transpose_grid(grid)
        expected = [
            ['A', 'D'],
            ['B', 'E'],
            ['C', 'F']
        ]
        
        self.assertEqual(transposed, expected)
        
        # Двічі транспонувати має повернути оригінал
        double_transposed = self.cipher._transpose_grid(transposed)
        self.assertEqual(double_transposed, grid)
    
    def test_invalid_key_length(self):
        """Тест з ключем невірної довжини"""
        with self.assertRaises(ValueError):
            # Ключ закороткий
            cipher = DoubleTranspositionCipher([1, 2], [1, 2, 3])
            cipher._apply_row_permutation([['A'], ['B'], ['C']], [1, 2], encrypt=True)
    
   
    
    def test_padding_removal(self):
        """Тест видалення заповнювачів"""
        cipher = DoubleTranspositionCipher([1, 2], [1, 2])
        text = "A"
        
        encrypted = cipher.encrypt(text)
        decrypted = cipher.decrypt(encrypted)
        
        # Перевіряємо що заповнювачі видалені
        self.assertEqual(decrypted, text)
        self.assertFalse('X' in decrypted)
    
    def test_single_row_key(self):
        """Тест з ключем з одного рядка"""
        cipher = DoubleTranspositionCipher([1], [1, 2, 3])
        text = "ABC"
        
        encrypted = cipher.encrypt(text)
        decrypted = cipher.decrypt(encrypted)
        
        self.assertEqual(decrypted, text)


def main():
    """Запуск тестів"""
    suite = unittest.TestLoader().loadTestsFromTestCase(TestDoubleTranspositionCipher)
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Статистика
    print(f"\n{'='*50}")
    print(f"Тестів виконано: {result.testsRun}")
    print(f"Помилок: {len(result.errors)}")
    print(f"Невдалих тестів: {len(result.failures)}")
    print(f"Успішних тестів: {result.testsRun - len(result.errors) - len(result.failures)}")
    
    return result


if __name__ == "__main__":
    main()