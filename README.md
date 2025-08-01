███████╗██╗   ██╗██╗██╗     ██╗   ██╗██████╗ ██╗      
██╔════╝██║   ██║██║██║     ██║   ██║██╔══██╗██║     
█████╗  ██║   ██║██║██║     ██║   ██║██████╔╝██║     
██╔══╝  ╚██╗ ██╔╝██║██║     ██║   ██║██╔══██╗██║     
███████╗ ╚████╔╝ ██║███████╗╚██████╔╝██║  ██║███████╗
╚══════╝  ╚═══╝  ╚═╝╚══════╝ ╚═════╝ ╚═╝  ╚═╝╚══════╝
                                                      v4.0

          Internationalized Domain Name (IDN) Homograph Attack Toolkit
             Classroom Edition - For Educational Demonstrations Only

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
 by UNDEADSEC - Alisson Moretto (@UndeadSec) AND Basty-devel - Sebastian Friedrich Nestler 
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

[!] WARNING: 
This tool demonstrates security vulnerabilities for educational purposes only.
Use only in controlled environments with explicit permission. The developer
assumes no liability for misuse of this software.

■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■
🔥 FEATURES:
■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■

✓ 50+ Unicode Homograph Characters - Cyrillic, Greek, Armenian, and Cherokee
✓ Advanced Visual Spoofing Techniques
✓ Domain Availability Checking via WHOIS
✓ Network Connection Testing
✓ Batch Processing from Files
✓ Detailed Technical Reporting
✓ Position Tracking for Character Replacements
✓ Color-coded Terminal Interface
✓ Cross-Platform Compatibility (Windows/Linux/macOS)

■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■
🚀 INSTALLATION:
■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■

1. Install Python 3.10+:
   https://www.python.org/downloads/

2. Install required libraries:
   pip install python-nmap python-whois

3. Download EvilURL4:
   git clone https://github.com/UndeadSec/EvilURL.git
   cd EvilURL

■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■
💻 USAGE EXAMPLES:
■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■

1. Basic homograph generation:
   python evilURL4.py -d google.com -g

2. Full analysis with connection testing and availability check:
   python evilURL4.py -d paypal.com -g -c -a

3. Batch processing from file:
   python evilURL4.py -f targets.txt -o results.txt

4. Check domain availability only:
   python evilURL4.py -d amazon.com -a

5. Save output to file:
   python evilURL4.py -d facebook.com -g -o variants.txt

■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■
🔬 SAMPLE OUTPUT:
■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■

[+] Target Domain: google.com
[*] Base Name: google
[*] TLD: com

[~] Original Connection: UP

[+] Generated 15 homograph variants

»» Homograph: gооgle.com
[*] Replacements: o→о(pos:1), o→о(pos:2)
[*] Unicode Descriptions: Cyrillic Small Letter O
[~] Connection Test: DOWN
[~] Domain Status: AVAILABLE

»» Homograph: gоoglе.com
[*] Replacements: o→о(pos:1), o→о(pos:2), e→е(pos:4)
[*] Unicode Descriptions: Cyrillic Small Letter O, Cyrillic Small Letter Ie
[~] Connection Test: DOWN
[~] Domain Status: REGISTERED

■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■
💡 PEDAGOGICAL APPLICATIONS:
■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■

• Demonstrate browser handling of Internationalized Domain Names
• Show how attackers create visually identical phishing domains
• Test domain registrar security measures
• Explore Unicode character similarities
• Teach detection techniques for homograph attacks
• Conduct cybersecurity awareness training

■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■
⚠️ LEGAL & ETHICAL CONSIDERATIONS:
■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■

• Use ONLY in authorized educational environments
• Never test against domains you don't own
• Obtain written permission before demonstrations
• Respect all applicable laws and regulations
• This tool reveals vulnerabilities - not exploits
• Report discovered vulnerabilities responsibly

■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■
🌐 RESOURCES & REFERENCES:
■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■

• Unicode Technical Standard #39: https://unicode.org/reports/tr39/
• ICANN IDN Implementation Guidelines
• Browser Homograph Attack Test: https://www.xudongz.com/blog/2017/idn-phishing/
• OWASP IDN Homograph Attack Documentation

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
[ "The best weapon against a dangerous technology is understanding" ]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
