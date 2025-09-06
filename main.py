import toga
from toga.style import Pack
from toga.style.pack import COLUMN


class CircleDrawingApp(toga.App):
    def startup(self):
        """Инициализация приложения"""
        # Создание главного окна
        self.main_window = toga.MainWindow(
            title="Рисование кругов по клику",
            size=(800, 600)
        )

        # Создание холста с обработчиками событий мыши
        self.canvas = toga.Canvas(style=Pack(flex=1))

        # Явная привязка обработчиков событий
        self.canvas.on_press = self.on_mouse_press

        # Создание контейнера и добавление холста
        box = toga.Box(children=[self.canvas], style=Pack(direction=COLUMN, flex=1))
        self.main_window.content = box
        self.main_window.show()

    def on_mouse_press(self, widget, x, y, **kwargs):
        """Обработчик нажатия кнопки мыши"""
        print(f"Мышь нажата в позиции: ({x}, {y})")  # Для отладки

        # Проверяем, что это левая кнопка мыши
        # В разных системах номер кнопки может отличаться
        try:
            button = kwargs.get('button', 0)
            print(f"Нажата кнопка: {button}")

            # Попробуем оба возможных значения для левой кнопки
            if button == 0 or button == 1:  # 0 или 1 - левая кнопка мыши
                self.draw_circle(x, y)
                print("Круг нарисован")
            else:
                print(f"Нажата не левая кнопка: {button}")

        except Exception as e:
            print(f"Ошибка в обработчике мыши: {e}")

    def draw_circle(self, x, y):
        """Рисование круга с центром в указанных координатах"""
        radius = 20  # Радиус круга

        try:
            # Создание круга с синей границей и голубой заливкой
            with self.canvas.Fill(color="lightblue") as fill:
                fill.arc(x, y, radius, 0, 2 * 3.14159)

            with self.canvas.Stroke(line_width=2.0, color="blue") as stroke:
                stroke.arc(x, y, radius, 0, 2 * 3.14159)

            # Принудительная перерисовка холста
            self.canvas.refresh()

        except Exception as e:
            print(f"Ошибка при рисовании: {e}")


def main():
    """Создание и запуск приложения"""
    return CircleDrawingApp(
        formal_name="Circle Drawer",
        app_id="org.example.circledraw",
        app_name="Рисовалка кругов"
    )


if __name__ == "__main__":
    app = main()
    app.main_loop()