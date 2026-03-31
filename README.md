# 🔗 URL Shortener

A simple Python-based URL Shortener that converts long URLs into short, unique codes and allows quick retrieval using local JSON storage.

---

## 🌐 Overview

The **URL Shortener** is a command-line application that helps users shorten long URLs into manageable short codes. It stores URL mappings locally in a JSON file and retrieves the original URL using the generated code.

---

## 🚀 Features

* 🔗 Shorten long URLs into unique codes
* 📥 Retrieve original URLs using short codes
* 💾 Local storage using JSON file
* 🔍 Duplicate URL detection
* ✅ Basic URL validation using Regex
* ⚡ Fast and lightweight CLI application

---

## 🛠️ Tech Stack

* **Language:** Python
* **Libraries:**

  * json
  * os
  * uuid
  * re

---

## 📂 Project Structure

```id="a19d8f"
URL-Shortener/
│
├── main.py            # Main application file
├── url_data.json      # Stored URL mappings
├── README.md          # Documentation
```

---

## ⚙️ How to Run

### 1️⃣ Clone the Repository

```bash id="v1rj3m"
git clone https://github.com/your-username/url-shortener.git
cd url-shortener
```

---

### 2️⃣ Run the Program

```bash id="c1p8lf"
python main.py
```

---

## 📋 Usage

After running the program, you will see:

```id="k3n7yt"
--- URL Shortener ---
1. Shorten URL
2. Retrieve URL
3. Exit
```

### ➤ Option 1: Shorten URL

* Enter a long URL
* Program generates a short code

### ➤ Option 2: Retrieve URL

* Enter short code
* Program returns original URL

---

## 📦 Example

```id="y8xj2d"
Enter URL: https://example.com/very/long/url
Short URL: a1b2c3

Enter short code: a1b2c3
Original URL: https://example.com/very/long/url
```

---

## 🔐 Notes

* Data is stored locally in `url_data.json`
* No internet or external API is used
* Not suitable for production use (no database or scaling)

---

## 📈 Future Improvements

* 🌐 Convert into Flask Web App
* 🗄️ Use Database (SQLite / MongoDB)
* 📊 Add click tracking
* 🔗 Custom short URLs
* ☁️ Deploy online

---

## 👨‍💻 Author

**Niranjan Parmar**

---

## ⭐ Support

If you found this project useful, give it a ⭐ on GitHub 🚀
