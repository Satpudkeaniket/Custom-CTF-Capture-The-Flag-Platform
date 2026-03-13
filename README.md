
# 1. Clone the directory

# 2. Create virtual environment
python3 -m venv venv
source venv/bin/activate

# 3. Install dependencies
pip install cryptography colorama tabulate

# 4. Make executable
chmod +x ctf.py

# 5. Test the CTF platform
./ctf.py list
./ctf.py submit crypto1 CTF{caesar_is_weak}
./ctf.py leaderboard
