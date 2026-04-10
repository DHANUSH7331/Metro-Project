# Metro-Project

**🚇 Metro Ticket Booking System (Django)**

A web-based Metro Ticket Booking system built using Django that allows users to register, login, book tickets, generate QR codes and scan tickets for verification.

**📌 Features**

User Authentication (Register / Login / Logout)
Book Metro Tickets
Generate QR Code for each ticket
Send Ticket via Email
QR Code Scanning & Verification
Simple UI with Django Templates
Secure CSRF protected forms

**🛠 Tech Stack**

Layer	Technology
Backend	Django (Python)
Frontend	HTML, CSS
QR Generation	qrcode, Pillow
Email Service	Django EmailMessage
Database	SQLite (default)


**📂 Project Structure**

Metro/

│
├── Metro/                 # Project settings

├── home/                  # Main app

│   ├── templates/

│   ├── static/

│   ├── views.py

│   ├── urls.py

│

├── manage.py

└── requirements.txt

**⚙️ Installation & Setup**

1️⃣ Clone Repository
git clone https://github.com/YOUR_USERNAME/Metro-Project.git
cd Metro-Project

2️⃣ Create Virtual Environment
python -m venv KGF
KGF\Scripts\activate

3️⃣ Install Requirements
pip install django qrcode pillow

4️⃣ Run Server
python manage.py runserver


Open:

http://127.0.0.1:8000/

**👤 Authentication Module**

Users can:

Register new account
Login securely
Logout session

<img width="1919" height="948" alt="Screenshot 2026-04-10 161055" src="https://github.com/user-attachments/assets/7d9ca04c-49d4-4bed-b44c-3e5b08d5b39c" />

**Login Module**

<img width="1918" height="948" alt="Screenshot 2026-04-10 161132" src="https://github.com/user-attachments/assets/1551ecff-65cd-49cd-82c7-69716ae8b7b0" />


**🎫 Ticket Booking Module**

Users can:

Select source & destination
Book ticket
Generate QR code automatically
Receive ticket via email

<img width="1919" height="947" alt="Screenshot 2026-04-10 161159" src="https://github.com/user-attachments/assets/417bc30f-f452-4c5f-81ba-5fc1b65a09d0" />

<img width="1918" height="950" alt="Screenshot 2026-04-10 161154" src="https://github.com/user-attachments/assets/8d915d3a-d3c0-4503-9524-3bcd70884da8" />


**🔍 QR Code Scanning Module**

Admin/Scanner can:

Scan QR code
Validate ticket details
Prevent duplicate usage

<img width="1919" height="949" alt="Screenshot 2026-04-10 161206" src="https://github.com/user-attachments/assets/b8e2991a-e730-4f35-8638-c385af34c8fe" />


**🔐 Security**

CSRF Protection enabled
Login required for booking
Session-based authentication

**🚀 Future Improvements**

Payment Gateway Integration
Live Metro Schedule API
Ticket History Dashboard
Admin Panel Analytics

**👨‍💻 Author**

Dhanush
Backend Developer
