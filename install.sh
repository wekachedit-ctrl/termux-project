pkg update -y && pkg upgrade -y

pkg install python git -y

pip install telethon

git clone https://github.com/wekachedit-ctrl/termux-project.git project

cd project

python main.py
