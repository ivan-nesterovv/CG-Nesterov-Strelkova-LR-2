import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import Image, ImageTk, ImageDraw
import math


class ImageProcessor:
    def __init__(self, root):
        self.root = root
        self.root.title("Обработка изображений - Tkinter Edition")
        self.root.geometry("1000x700")

        self.image1 = None
        self.image2 = None

        self.init_ui()

    def init_ui(self):
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        left_frame = ttk.Frame(main_frame, width=300)
        left_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 5))
        left_frame.pack_propagate(False)

        right_frame = ttk.Frame(main_frame)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        self.create_controls(left_frame)
        self.create_image_areas(right_frame)

    def create_controls(self, parent):
        triangle_frame = ttk.LabelFrame(parent, text="Параметры треугольника", padding=5)
        triangle_frame.pack(fill=tk.X, pady=(0, 5))

        ttk.Label(triangle_frame, text="x1:").grid(row=0, column=0, sticky=tk.W)
        self.edit_center_x = ttk.Entry(triangle_frame, width=10)
        self.edit_center_x.insert(0, "250")
        self.edit_center_x.grid(row=0, column=1, padx=(5, 0))

        ttk.Label(triangle_frame, text="y1:").grid(row=1, column=0, sticky=tk.W)
        self.edit_center_y = ttk.Entry(triangle_frame, width=10)
        self.edit_center_y.insert(0, "250")
        self.edit_center_y.grid(row=1, column=1, padx=(5, 0))

        ttk.Label(triangle_frame, text="R:").grid(row=2, column=0, sticky=tk.W)
        self.edit_size = ttk.Entry(triangle_frame, width=10)
        self.edit_size.insert(0, "100")
        self.edit_size.grid(row=2, column=1, padx=(5, 0))

        ttk.Label(triangle_frame, text="x2:").grid(row=3, column=0, sticky=tk.W)
        self.edit_offset_x = ttk.Entry(triangle_frame, width=10)
        self.edit_offset_x.insert(0, "-900")
        self.edit_offset_x.grid(row=3, column=1, padx=(5, 0))

        ttk.Label(triangle_frame, text="y2:").grid(row=4, column=0, sticky=tk.W)
        self.edit_offset_y = ttk.Entry(triangle_frame, width=10)
        self.edit_offset_y.insert(0, "-900")
        self.edit_offset_y.grid(row=4, column=1, padx=(5, 0))

        size_frame = ttk.LabelFrame(parent, text="Размер изображения", padding=5)
        size_frame.pack(fill=tk.X, pady=(0, 5))

        ttk.Label(size_frame, text="Width:").grid(row=0, column=0, sticky=tk.W)
        self.edit_width = ttk.Entry(size_frame, width=10)
        self.edit_width.insert(0, "300")
        self.edit_width.grid(row=0, column=1, padx=(5, 0))

        ttk.Label(size_frame, text="Height:").grid(row=1, column=0, sticky=tk.W)
        self.edit_height = ttk.Entry(size_frame, width=10)
        self.edit_height.insert(0, "300")
        self.edit_height.grid(row=1, column=1, padx=(5, 0))

        buttons_frame = ttk.Frame(parent)
        buttons_frame.pack(fill=tk.X, pady=(0, 5))

        self.btn_create = ttk.Button(buttons_frame, text="Создать", command=self.create_image)
        self.btn_create.pack(fill=tk.X, pady=2)

        self.btn_open = ttk.Button(buttons_frame, text="Открыть", command=self.open_image)
        self.btn_open.pack(fill=tk.X, pady=2)

        self.btn_transfer = ttk.Button(buttons_frame, text="Перенести", command=self.transfer_area)
        self.btn_transfer.pack(fill=tk.X, pady=2)

        self.btn_coords = ttk.Button(buttons_frame, text="Координаты", command=self.draw_coordinates)
        self.btn_coords.pack(fill=tk.X, pady=2)

        self.btn_graph = ttk.Button(buttons_frame, text="Sin(x^2)", command=self.draw_graph)
        self.btn_graph.pack(fill=tk.X, pady=2)

        self.btn_save = ttk.Button(buttons_frame, text="Сохранить", command=self.save_image)
        self.btn_save.pack(fill=tk.X, pady=2)

        self.btn_save_pbm = ttk.Button(buttons_frame, text="Сохранить в формате PPM (P3)",
                                       command=self.save_image_ppm_p3)
        self.btn_save_pbm.pack(fill=tk.X, pady=2)

    def create_image_areas(self, parent):
        image1_frame = ttk.LabelFrame(parent, text="Новое изображение", padding=5)
        image1_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 5))

        self.canvas1 = tk.Canvas(image1_frame, width=400, height=300, bg="white", relief=tk.SUNKEN, bd=1)
        self.canvas1.pack()
        self.canvas1.create_text(200, 150, text="Нет изображения", fill="gray")

        image2_frame = ttk.LabelFrame(parent, text="Исходное изображение", padding=5)
        image2_frame.pack(fill=tk.BOTH, expand=True)

        self.canvas2 = tk.Canvas(image2_frame, width=400, height=300, bg="white", relief=tk.SUNKEN, bd=1)
        self.canvas2.pack()
        self.canvas2.create_text(200, 150, text="Нет изображения", fill="gray")

    def create_image(self):
        try:
            width = int(self.edit_width.get())
            height = int(self.edit_height.get())

            if width <= 0 or height <= 0:
                messagebox.showerror("Ошибка", "Недопустимые размеры нового изображения")
                return

            self.image1 = Image.new("RGB", (width, height), (255, 255, 255))
            self.update_image_display()

        except ValueError:
            messagebox.showerror("Ошибка", "Недопустимые размеры нового изображения")

    def open_image(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("Image files", "*.png *.jpg *.jpeg *.bmp"), ("All files", "*.*")]
        )

        if file_path:
            try:
                self.image2 = Image.open(file_path).convert("RGB")
                self.update_image2_display()
            except Exception as e:
                messagebox.showerror("Ошибка", f"Невозможно открыть изображение: {str(e)}")

    def is_point_in_triangle(self, px, py, vertices):
        x1, y1 = vertices[0]
        x2, y2 = vertices[1]
        x3, y3 = vertices[2]

        denominator = ((y2 - y3) * (x1 - x3) + (x3 - x2) * (y1 - y3))
        if denominator == 0:
            return False

        a = ((y2 - y3) * (px - x3) + (x3 - x2) * (py - y3)) / denominator
        b = ((y3 - y1) * (px - x3) + (x1 - x3) * (py - y3)) / denominator
        c = 1 - a - b

        return 0 <= a <= 1 and 0 <= b <= 1 and 0 <= c <= 1

    def is_point_on_edge(self, px, py, vertices, tolerance=1.0):
        for i in range(3):
            x1, y1 = vertices[i]
            x2, y2 = vertices[(i + 1) % 3]

            line_length = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
            if line_length == 0:
                continue

            distance = abs((y2 - y1) * px - (x2 - x1) * py + x2 * y1 - y2 * x1) / line_length

            dot1 = (px - x1) * (x2 - x1) + (py - y1) * (y2 - y1)
            dot2 = (px - x2) * (x1 - x2) + (py - y2) * (y1 - y2)

            if distance <= tolerance and dot1 >= 0 and dot2 >= 0:
                return True
        return False

    def get_triangle_vertices(self, center_x, center_y, size):
        height = size * math.sqrt(3) / 2

        vertices = [
            (center_x, center_y - height / 2),
            (center_x - size / 2, center_y + height / 2),
            (center_x + size / 2, center_y + height / 2)
        ]
        return vertices

    def transfer_area(self):
        if self.image1 is None or self.image2 is None:
            messagebox.showerror("Ошибка", "Оба изображения должны быть загружены")
            return

        try:
            center_x = int(self.edit_center_x.get())
            center_y = int(self.edit_center_y.get())
            size = int(self.edit_size.get())
            offset_x = int(self.edit_offset_x.get())
            offset_y = int(self.edit_offset_y.get())
        except ValueError:
            messagebox.showerror("Ошибка", "Недопустимые параметры треугольника")
            return

        vertices = self.get_triangle_vertices(center_x, center_y, size)

        draw = ImageDraw.Draw(self.image1)
        pixels2 = self.image2.load()

        for py in range(self.image1.height):
            for px in range(self.image1.width):
                if self.is_point_in_triangle(px, py, vertices):
                    src_x = px - offset_x
                    src_y = py - offset_y

                    if (0 <= src_x < self.image2.width and
                            0 <= src_y < self.image2.height):
                        color = pixels2[src_x, src_y]
                        draw.point((px, py), fill=color)
                    else:
                        draw.point((px, py), fill=(0, 0, 0))
                elif self.is_point_on_edge(px, py, vertices):
                    draw.point((px, py), fill=(127, 255, 127))

        draw.polygon(vertices, outline=(255, 0, 0))

        self.update_image_display()

    def draw_coordinates(self):
        if self.image1 is None:
            messagebox.showerror("Ошибка", "Создайте новое изображение")
            return

        draw = ImageDraw.Draw(self.image1)
        h = self.image1.height
        w = self.image1.width
        center_y = h // 2

        draw.line([(10, h - 10), (10, 10)], fill=(0, 0, 0))
        draw.line([(5, 20), (10, 10), (15, 20)], fill=(0, 0, 0))

        draw.line([(10, center_y), (w - 10, center_y)], fill=(0, 0, 0))
        draw.line([(w - 20, center_y - 5), (w - 10, center_y), (w - 20, center_y + 5)], fill=(0, 0, 0))

        for i in range(0, (h - 40) // 20):
            draw.line([(10, center_y - i * 10), (8, center_y - i * 10)], fill=(0, 0, 0))
            draw.line([(10, center_y + i * 10), (8, center_y + i * 10)], fill=(0, 0, 0))

        for i in range(0, (w - 40) // 10):
            draw.line([((i + 1) * 10, center_y), ((i + 1) * 10, center_y + 2)], fill=(0, 0, 0))

        draw.text((15, 15), "Y", fill=(0, 0, 0))
        draw.text((w - 15, center_y - 20), "X", fill=(0, 0, 0))

        draw.text((12, center_y + 5), "0", fill=(0, 0, 0))

        self.update_image_display()

    def draw_graph(self):
        if self.image1 is None:
            messagebox.showerror("Ошибка", "Создайте новое изображение")
            return

        self.draw_coordinates()

        draw = ImageDraw.Draw(self.image1)
        h = self.image1.height
        w = self.image1.width
        center_y = h // 2

        x_scale = 0.05
        y_scale = 80

        prev_x = 10
        prev_y = center_y

        for i in range(1, w - 20):
            x = i * x_scale
            y_value = math.sin(x * x)

            current_x = i + 10
            current_y = center_y - int(y_value * y_scale)

            draw.line([(prev_x, prev_y), (current_x, current_y)], fill=(0, 0, 255), width=2)

            prev_x, prev_y = current_x, current_y

        self.update_image_display()

    def save_image(self):
        if self.image1 is None:
            messagebox.showerror("Ошибка", "Нет нового изображения для сохранения")
            return

        file_path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG files", "*.png"), ("JPEG files", "*.jpg"), ("BMP files", "*.bmp")]
        )

        if file_path:
            try:
                self.image1.save(file_path)
            except Exception as e:
                messagebox.showerror("Ошибка", f"Невозможно сохранить изображение: {str(e)}")

    def save_image_ppm_p3(self):
        if self.image1 is None:
            messagebox.showerror("Ошибка", "Нет нового изображения для сохранения")
            return

        file_path = filedialog.asksaveasfilename(
            defaultextension=".ppm",
            filetypes=[("PPM files", "*.ppm"), ("All files", "*.*")]
        )

        if file_path:
            try:
                self.save_ppm_p3_format(file_path)
                messagebox.showinfo("Успех", f"Изображение сохранено в формате PPM (P3): {file_path}")
            except Exception as e:
                messagebox.showerror("Ошибка", f"Невозможно сохранить изображение в формате PPM: {str(e)}")

    def save_ppm_p3_format(self, file_path):
        with open(file_path, 'w') as f:
            f.write("P3\n")
            f.write(f"{self.image1.width} {self.image1.height}\n")
            f.write("255\n")

            pixels = self.image1.load()

            for y in range(self.image1.height):
                line = []
                for x in range(self.image1.width):
                    r, g, b = pixels[x, y]
                    line.extend([str(r), str(g), str(b)])

                current_line = []
                for value in line:
                    if len(' '.join(current_line + [value])) > 70:
                        f.write(' '.join(current_line) + '\n')
                        current_line = [value]
                    else:
                        current_line.append(value)

                if current_line:
                    f.write(' '.join(current_line) + '\n')

    def update_image_display(self):
        if self.image1:
            display_img = self.image1.copy()
            if display_img.width > 400 or display_img.height > 300:
                display_img.thumbnail((400, 300))

            self.photo1 = ImageTk.PhotoImage(display_img)
            self.canvas1.delete("all")
            self.canvas1.create_image(200, 150, image=self.photo1)

    def update_image2_display(self):
        if self.image2:
            display_img = self.image2.copy()
            if display_img.width > 400 or display_img.height > 300:
                display_img.thumbnail((400, 300))

            self.photo2 = ImageTk.PhotoImage(display_img)
            self.canvas2.delete("all")
            self.canvas2.create_image(200, 150, image=self.photo2)


if __name__ == "__main__":
    root = tk.Tk()
    app = ImageProcessor(root)
    root.mainloop()