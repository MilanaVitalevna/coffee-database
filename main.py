import sys
import sqlite3
from PyQt5 import uic
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidgetItem, QMessageBox
from PyQt5.QtCore import Qt


class CoffeeApp(QMainWindow):
    def __init__(self):
        super().__init__()
        
        # Загружаем интерфейс
        uic.loadUi('main.ui', self)
        
        # Настраиваем таблицу
        self.setup_table()
        
        # Подключаем кнопку
        self.refreshButton.clicked.connect(self.load_coffee_data)
        
        # Загружаем данные при запуске
        self.load_coffee_data()
        
    def setup_table(self):
        """Настройка таблицы"""
        # Устанавливаем заголовки столбцов
        headers = ["ID", "Название", "Обжарка", "Тип", "Описание вкуса", "Цена (руб)", "Объем (г)"]
        self.coffeeTable.setHorizontalHeaderLabels(headers)
        
        # Настраиваем растяжение столбцов
        self.coffeeTable.horizontalHeader().setStretchLastSection(True)
        self.coffeeTable.setColumnWidth(0, 50)    # ID
        self.coffeeTable.setColumnWidth(1, 150)   # Название
        self.coffeeTable.setColumnWidth(2, 100)   # Обжарка
        self.coffeeTable.setColumnWidth(3, 100)   # Тип
        self.coffeeTable.setColumnWidth(4, 250)   # Описание
        self.coffeeTable.setColumnWidth(5, 100)   # Цена
        self.coffeeTable.setColumnWidth(6, 100)   # Объем
        
        # Включаем альтернативные цвета строк
        self.coffeeTable.setAlternatingRowColors(True)
        
    def load_coffee_data(self):
        """Загрузка данных из базы данных"""
        try:
            # Подключаемся к базе данных
            conn = sqlite3.connect('coffee.sqlite')
            cursor = conn.cursor()
            
            # Выполняем запрос
            cursor.execute("""
                SELECT id, name, roast_level, type, taste_description, price, package_volume 
                FROM coffee 
                ORDER BY id
            """)
            
            # Получаем все записи
            records = cursor.fetchall()
            
            # Устанавливаем количество строк в таблице
            self.coffeeTable.setRowCount(len(records))
            
            # Заполняем таблицу данными
            for row_index, record in enumerate(records):
                for col_index, value in enumerate(record):
                    item = QTableWidgetItem(str(value))
                    
                    # Выравнивание для числовых полей
                    if col_index in [0, 5, 6]:  # ID, Цена, Объем
                        item.setTextAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    
                    # Форматирование цены
                    if col_index == 5:  # Цена
                        item.setText(f"{float(value):.2f}")
                    
                    self.coffeeTable.setItem(row_index, col_index, item)
            
            # Обновляем статус
            self.statusLabel.setText(f"Загружено записей: {len(records)}")
            
            # Закрываем соединение
            conn.close()
            
        except sqlite3.Error as e:
            QMessageBox.critical(self, "Ошибка базы данных", 
                               f"Не удалось загрузить данные:\n{str(e)}")
            self.statusLabel.setText("Ошибка загрузки данных")
        except Exception as e:
            QMessageBox.critical(self, "Ошибка", 
                               f"Произошла ошибка:\n{str(e)}")
            self.statusLabel.setText("Ошибка")

    def closeEvent(self, event):
        """Действие при закрытии окна"""
        reply = QMessageBox.question(self, 'Выход',
                                   "Вы уверены, что хотите выйти?",
                                   QMessageBox.Yes | QMessageBox.No,
                                   QMessageBox.No)
        
        if reply == QMessageBox.Yes:
            event.accept()
        else:
            event.ignore()


def main():
    app = QApplication(sys.argv)
    window = CoffeeApp()
    window.show()
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()
