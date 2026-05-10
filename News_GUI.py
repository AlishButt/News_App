import requests
from tkinter import *
from urllib.request import urlopen
from PIL import Image, ImageTk
import io
import webbrowser


class NewsApp:

    def __init__(self):

        self.root = Tk()
        self.root.title("News App")
        self.root.geometry("400x600")
        self.root.configure(bg="black")
        self.root.resizable(False, False)

        self.index = 0

        # Fetch news
        url = "https://newsapi.org/v2/top-headlines?country=us&apiKey=3640f9472a3340bb98bb666d8d4c5d6a"

        self.data = requests.get(url).json()["articles"]

        # Cache images
        self.images = []

        for article in self.data:

            try:
                image_url = article["urlToImage"]

                raw_data = urlopen(image_url).read()

                im = Image.open(io.BytesIO(raw_data))
                im = im.resize((350, 220))

                photo = ImageTk.PhotoImage(im)

            except:
                im = Image.new("RGB", (350, 220), color="gray")
                photo = ImageTk.PhotoImage(im)

            self.images.append(photo)

        # Widgets
        self.image_label = Label(self.root, bg="black")
        self.image_label.pack(pady=10)

        self.heading = Label(
            self.root,
            font=("Arial", 16, "bold"),
            bg="black",
            fg="white",
            wraplength=350,
            justify="center",
            height=3
        )

        self.heading.pack(pady=10)

        self.description = Label(
            self.root,
            font=("Arial", 12),
            bg="black",
            fg="white",
            wraplength=350,
            justify="center",
            height=5
        )

        self.description.pack(pady=10)

        frame = Frame(self.root, bg="black")
        frame.pack(pady=20)

        self.prev_button = Button(
            frame,
            text="Previous",
            width=12,
            height=2,
            command=self.prev_news
        )

        self.prev_button.pack(side=LEFT, padx=5)

        self.read_button = Button(
            frame,
            text="Read More",
            width=12,
            height=2
        )

        self.read_button.pack(side=LEFT, padx=5)

        self.next_button = Button(
            frame,
            text="Next",
            width=12,
            height=2,
            command=self.next_news
        )

        self.next_button.pack(side=LEFT, padx=5)

        self.show_news()

        self.root.mainloop()

    def show_news(self):

        article = self.data[self.index]

        # Image
        self.image_label.config(image=self.images[self.index])
        self.image_label.image = self.images[self.index]

        # Title
        self.heading.config(text=article["title"])

        # Description
        desc = article["description"]

        if desc is None:
            desc = "No Description Available"

        self.description.config(text=desc)

        # Read more button
        self.read_button.config(
            command=lambda: webbrowser.open(article["url"])
        )

        # Disable buttons
        if self.index == 0:
            self.prev_button.config(state=DISABLED)
        else:
            self.prev_button.config(state=NORMAL)

        if self.index == len(self.data) - 1:
            self.next_button.config(state=DISABLED)
        else:
            self.next_button.config(state=NORMAL)

    def next_news(self):

        self.index += 1
        self.show_news()

    def prev_news(self):

        self.index -= 1
        self.show_news()


obj = NewsApp()