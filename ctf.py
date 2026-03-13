#!/usr/bin/env python3
import hashlib
import base64
import argparse
from cryptography.fernet import Fernet
from tabulate import tabulate
from colorama import init, Fore, Style
import os
import json

init()

class CTFPlatform:
    def __init__(self):
        self.challenges = {
            'crypto1': {
                'name': 'Caesar Cipher',
                'category': 'Crypto',
                'points': 100,
                'flag': 'CTF{caesar_is_weak}',
                'hash': 'e4d909c290d0fb1ca068ffaddf22cbd0'
            },
            'web1': {
                'name': 'SQL Injection',
                'category': 'Web',
                'points': 200,
                'flag': 'CTF{sqlmap_is_your_friend}',
                'hash': 'a8b5c3e7f2d1b9a4c6e8f0d2b5a7c9e1'
            },
            'reverse1': {
                'name': 'String Finder',
                'category': 'Reverse',
                'points': 150,
                'flag': 'CTF{strings_ftw}',
                'hash': 'b2f8a1c5d7e9f3b6a4c8d2e5f7b9a1c3'
            }
        }
        self.scores = {}
    
    def submit_flag(self, challenge, flag):
        if challenge not in self.challenges:
            return f"[{Fore.RED}ERROR{Style.RESET_ALL}] Challenge '{challenge}' not found"
        
        flag_hash = hashlib.md5(flag.encode()).hexdigest()
        if flag_hash == self.challenges[challenge]['hash']:
            points = self.challenges[challenge]['points']
            self.scores[challenge] = points
            return f"[{Fore.GREEN}CORRECT!{Style.RESET_ALL}] +{points} points! Flag: {self.challenges[challenge]['flag']}"
        else:
            return f"[{Fore.RED}WRONG{Style.RESET_ALL}] Try again!"
    
    def show_leaderboard(self):
        if not self.scores:
            return "No submissions yet!"
        
        table = []
        total = sum(self.scores.values())
        table.append(['TOTAL', total])
        for challenge, points in self.scores.items():
            table.append([challenge, points])
        
        return tabulate(table, headers=['Challenge', 'Points'], tablefmt='grid')
    
    def list_challenges(self):
        table = []
        for key, challenge in self.challenges.items():
            table.append([key, challenge['name'], challenge['category'], challenge['points']])
        return tabulate(table, headers=['ID', 'Name', 'Category', 'Points'], tablefmt='grid')

def main():
    ctf = CTFPlatform()
    
    parser = argparse.ArgumentParser(description='CTF CLI Platform')
    subparsers = parser.add_subparsers(dest='command')
    
    # List challenges
    list_parser = subparsers.add_parser('list', help='List all challenges')
    
    # Submit flag
    submit_parser = subparsers.add_parser('submit', help='Submit a flag')
    submit_parser.add_argument('challenge', help='Challenge ID')
    submit_parser.add_argument('flag', help='Your flag')
    
    # Leaderboard
    subparsers.add_parser('leaderboard', help='Show scoreboard')
    
    args = parser.parse_args()
    
    if args.command == 'list':
        print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
        print("AVAILABLE CHALLENGES")
        print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
        print(ctf.list_challenges())
    
    elif args.command == 'submit':
        result = ctf.submit_flag(args.challenge, args.flag)
        print(result)
    
    elif args.command == 'leaderboard':
        print(f"{Fore.GREEN}{'='*60}{Style.RESET_ALL}")
        print("CTF LEADERBOARD")
        print(f"{Fore.GREEN}{'='*60}{Style.RESET_ALL}")
        print(ctf.show_leaderboard())
    
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
