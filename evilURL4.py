#!/usr/bin/env python3
#------------------------------------------------------
#      BY: UNDEADSEC from BRAZIL :) AND Basty-devel from Germany
#      YouTube: https://www.youtube.com/c/UndeadSec
#      Github: https://github.com/UndeadSec/EvilURL
#      Version: 4.0 - EvilURL4 (Classroom Edition)
#------------------------------------------------------
import os
import sys
import argparse
import itertools
import socket
try:
    import whois # type: ignore
except ImportError:
    print("The 'whois' module is not installed. Please run 'pip install python-whois'.")
    sys.exit(1)
from datetime import datetime
from urllib.parse import urlparse

# ANSI color codes
RED, WHITE, GREEN, END, YELLOW, CYAN = (
    '\033[91m', '\33[97m', '\033[1;32m', '\033[0m', '\33[93m', '\033[96m'
)

# Extended Cyrillic characters similar to Latin letters
EVIL_MAP = {
    'a': ['\u0430', '\u04D0', '\u0101'],  # а, Ӑ, ā
    'b': ['\u042C', '\u13CF'],            # ь, Ꮟ
    'c': ['\u0441', '\u03F2', '\u03C2'],  # с, ϲ, ς
    'd': ['\u0501', '\u217E'],            # ԁ, ⅾ
    'e': ['\u0435', '\u04BD', '\u0113'],  # е, ӽ, ē
    'f': ['\u04FB', '\u0584'],            # ӻ, ք
    'g': ['\u0581', '\u0260'],            # ց, ɠ
    'h': ['\u04BB', '\u13C2'],            # һ, Ꮒ
    'i': ['\u0456', '\u037F', '\u0268'],  # і, Ϳ, ɨ
    'j': ['\u0458', '\u037F'],            # ј, Ϳ
    'k': ['\u13E6', '\u04C3'],            # Ꮶ, Ӄ
    'l': ['\u04CF', '\u217C'],            # ӏ, ⅼ
    'm': ['\u13B8', '\u217F'],            # Ꮈ, ⅿ
    'n': ['\u0578', '\u057C'],            # ն, ռ
    'o': ['\u043E', '\u03BF', '\u0585'],  # о, ο, օ
    'p': ['\u0440', '\u03F1'],            # р, ϱ
    'q': ['\u051B', '\u0563'],            # ԛ, գ
    'r': ['\u1EA1', '\u0433'],            # ạ, г
    's': ['\u0455', '\u03C2'],            # ѕ, ς
    't': ['\u1E6D', '\u0442'],            # ṭ, т
    'u': ['\u057D', '\u057E'],            # մ, մ
    'v': ['\u1E7F', '\u0475'],            # ṿ, ѵ
    'w': ['\u051D', '\u0561'],            # ԝ, ա
    'x': ['\u0445', '\u04B3'],            # х, ҳ
    'y': ['\u0443', '\u04AF'],            # у, ү
    'z': ['\u1E93', '\u0225'],            # ẓ, ȥ
}

UNICODE_DESCRIPTIONS = {
    '\u0430': 'Cyrillic Small Letter A',
    '\u0441': 'Cyrillic Small Letter Es',
    '\u0435': 'Cyrillic Small Letter Ie',
    '\u0456': 'Cyrillic Small Letter Byelorussian-Ukrainian I',
    '\u0458': 'Cyrillic Small Letter Je',
    '\u04CF': 'Cyrillic Small Letter Palochka',
    '\u043E': 'Cyrillic Small Letter O',
    '\u0440': 'Cyrillic Small Letter Er',
    '\u0455': 'Cyrillic Small Letter Dze',
    '\u0445': 'Cyrillic Small Letter Ha',
    '\u0443': 'Cyrillic Small Letter U',
    '\u0501': 'Cyrillic Small Letter Komi De',
    '\u051B': 'Cyrillic Small Letter Qa',
    '\u051D': 'Cyrillic Small Letter We',
    '\u042C': 'Cyrillic Small Letter Soft Sign',
    '\u04D0': 'Cyrillic Small Letter A with Breve',
    '\u04BD': 'Cyrillic Small Letter Abkhasian Che',
    '\u04FB': 'Cyrillic Small Letter Shha with Descender',
    '\u04C3': 'Cyrillic Small Letter Ka with Hook',
    '\u03BF': 'Greek Small Letter Omicron',
    '\u03F1': 'Greek Rho Symbol',
    '\u03C2': 'Greek Small Letter Final Sigma',
    '\u1EA1': 'Latin Small Letter A with Dot Below',
    '\u1E6D': 'Latin Small Letter T with Dot Below',
    '\u1E7F': 'Latin Small Letter V with Dot Below',
    '\u1E93': 'Latin Small Letter Z with Dot Below',
    '\u217E': 'Small Roman Numeral Five Hundred',
    '\u13CF': 'Cherokee Letter Se',
    '\u13C2': 'Cherokee Letter Tli',
    '\u13E6': 'Cherokee Letter Go',
    '\u13B8': 'Cherokee Letter Tlu',
}

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_banner():
    # Fixed banner with escaped quotes
    banner = f"""{RED}
{RED}88888888888           88  88{END}  88        88  88888888ba   88           
{RED}88                    ""  88{END}  88        88  88      "8b  88           
{RED}88                        88{END}  88        88  88      ,8P  88           
{RED}88aaaaa  8b       d8  88  88{END}  88        88  88aaaaaa8P'  88           
{RED}88\"\"\"\"\"  `8b     d8'  88  88{END}  88        88  88\"\"\"\"88'    88      v4.0     
{RED}88        `8b   d8'   88  88{END}  88        88  88    `8b    88           
{RED}88         `8b,d8'    88  88{END}  Y8a.    .a8P  88     `8b   88           
{RED}88888888888  "8"      88  88{END}   `"Y8888Y"'   88      `8b  88888888  {END}

[ by {RED}Basty-devel - Sebastian Friedrich Nestler + UndeadSec - Alisson Moretto @UndeadSec{END} ]
[ Classroom Edition - IDN Homograph Demonstration ]
"""
    print(banner)

def clean_txt(txt):
    for code in (RED, WHITE, GREEN, END, YELLOW, CYAN):
        txt = txt.replace(code, '')
    return txt

def write_output(output, txt):
    with open(output, 'a', encoding='utf-8') as f:
        f.write(clean_txt(txt) + '\n')

def print_parser(txt, output=None):
    print(txt)
    if output:
        write_output(output, txt)

def check_domain_availability(domain):
    try:
        w = whois.whois(domain)
        return w.status is None
    except Exception:
        return True

def generate_evil_combinations(domain, tld):
    base_domain = domain.split('.')[0]
    replaceable_chars = [c for c in base_domain if c.lower() in EVIL_MAP]
    
    if not replaceable_chars:
        return []
    
    combinations = []
    char_positions = {char: [] for char in set(replaceable_chars)}
    
    # Map character positions
    for idx, char in enumerate(base_domain):
        if char.lower() in EVIL_MAP:
            char_positions[char].append(idx)
    
    # Generate all possible combinations of positions to replace
    all_combinations = []
    for char, positions in char_positions.items():
        char_combs = []
        for r in range(1, len(positions) + 1):
            char_combs.extend(itertools.combinations(positions, r))
        all_combinations.append(char_combs)
    
    # Generate final combinations
    for comb in itertools.product(*all_combinations):
        new_domain = list(base_domain)
        replacements = []
        for positions in comb:
            for pos in positions:
                orig_char = base_domain[pos]
                unicode_char = EVIL_MAP[orig_char.lower()][0]  # Use first variant
                new_domain[pos] = unicode_char
                replacements.append((orig_char, unicode_char, pos))
        evil_domain = ''.join(new_domain) + tld
        combinations.append((evil_domain, replacements))
    
    return combinations

def check_url_connection(url):
    try:
        parsed = urlparse(url)
        host = parsed.netloc or parsed.path.split('/')[0]
        ip = socket.gethostbyname(host)
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(3)
            s.connect((ip, 80))
        return True
    except Exception:
        return False

def process_domain(domain, args, output_file=None):
    if '.' not in domain:
        print_parser(f"{YELLOW}[!] Invalid domain: {domain}{END}", output_file)
        return
    
    tld = '.' + domain.split('.', 1)[1]
    base_name = domain.split('.')[0]
    
    print_parser(f'\n{GREEN}[+]{END} Target Domain: {CYAN}{domain}{END}', output_file)
    
    if args.check:
        status = "UP" if check_url_connection(domain) else "DOWN"
        color = GREEN if status == "UP" else RED
        print_parser(f'{GREEN}[~]{END} Original Connection: {color}{status}{END}', output_file)
    
    if args.generate:
        combinations = generate_evil_combinations(domain, tld)
        
        if not combinations:
            print_parser(f'{YELLOW}[!]{END} No valid character replacements found', output_file)
            return
        
        print_parser(f'{GREEN}[+]{END} Generated {len(combinations)} homograph variants', output_file)
        
        for evil_domain, replacements in combinations:
            print_parser(f'\n{RED}»» Homograph: {evil_domain}{END}', output_file)
            
            rep_info = ', '.join(
                f"{orig}{CYAN}→{RED}{uni}{WHITE}(pos:{pos})" 
                for orig, uni, pos in replacements
            )
            print_parser(f'{GREEN}[*]{END} Replacements: {rep_info}', output_file)
            
            if args.check:
                status = "UP" if check_url_connection(evil_domain) else "DOWN"
                color = GREEN if status == "UP" else RED
                print_parser(f'{GREEN}[~]{END} Connection Test: {color}{status}{END}', output_file)
            
            if args.availability:
                available = check_domain_availability(evil_domain)
                status = f"{GREEN}AVAILABLE{END}" if available else f"{RED}REGISTERED{END}"
                print_parser(f'{GREEN}[~]{END} Domain Status: {status}', output_file)

def process_file(input_file, args, output_file=None):
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            domains = [line.strip() for line in f if line.strip()]
        
        for domain in domains:
            process_domain(domain, args, output_file)
            
    except Exception as e:
        print_parser(f'{RED}[!]{END} File error: {str(e)}', output_file)

def main():
    parser = argparse.ArgumentParser(
        description="EvilURL4 Classroom Edition - IDN Homograph Generator",
        formatter_class=argparse.RawTextHelpFormatter,
        epilog="""Examples:
  %(prog)s -d google.com -g -c -a
  %(prog)s -f targets.txt -o results.txt
  %(prog)s -d facebook.com -g -o variants.txt
"""
    )
    parser.add_argument("-d", "--domain", help="Target domain name (e.g., example.com)")
    parser.add_argument("-g", "--generate", action="store_true", help="Generate homograph variants")
    parser.add_argument("-c", "--check", action="store_true", help="Check domain connections")
    parser.add_argument("-o", "--output", help="Save results to output file")
    parser.add_argument("-f", "--file", help="Process multiple domains from file")
    parser.add_argument("-a", "--availability", action="store_true", help="Check domain availability")
    
    args = parser.parse_args()
    
    if not any(vars(args).values()):
        clear_screen()
        print_banner()
        parser.print_help()
        return
    
    clear_screen()
    print_banner()
    
    output_file = args.output
    if output_file:
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(f"EvilURL4 Classroom Report - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
    
    if args.file:
        process_file(args.file, args, output_file)
    elif args.domain:
        process_domain(args.domain.lower(), args, output_file)
    
    if output_file:
        print_parser(f'\n{GREEN}[+]{END} Results saved to: {output_file}', None)

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{RED}[!]{END} Operation cancelled")
        sys.exit(0)
    except Exception as e:
        print(f"{RED}[!]{END} Error: {str(e)}")
        sys.exit(1)