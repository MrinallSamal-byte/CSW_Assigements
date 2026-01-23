"""
Assignment 2 - Question 8
Description: Write a Python program to process a list of email-like strings using L2,L3 functionalprogrammingtools. Theprogramshouldperformthefollowingtasks: a) Usefilter()withalambdafunctiontoextractonlyvalidemails(thosethat contain@andendwith.comor.org). b) Uselistcomprehensiontoextractthedomainnamesfromthevalidemails. c) Constructadictionarywhereeachkeyisadomainnameandeachvalueisits frequencycount. Input: A list of email-like strings (e.g., [”test@gmail.com”, ”hello123”, ”abc.org”, ”world@yahoo.com”]). ExampleOutput: ValidEmails: [”test@gmail.com”,”world@yahoo.com”] Domains: [”gmail”,”yahoo”] DomainFrequency: ”gmail”: 1,”yahoo”: 1
"""

# Solution for Question 8

def main():
    """Main function for Question 8"""
    print("Email Processing with Functional Programming")
    print("="*70)
    
    # Input list of email-like strings
    emails = ["test@gmail.com", "hello123", "abc@example.org", 
              "world@yahoo.com", "invalid.com", "user@site.net",
              "another@domain.com", "no-at-sign.org"]
    
    print("\nInput emails:")
    for email in emails:
        print(f"  {email}")
    
    # a) Use filter() with lambda to extract valid emails
    # Valid email must contain @ and end with .com or .org
    valid_emails = list(filter(
        lambda email: '@' in email and (email.endswith('.com') or email.endswith('.org')),
        emails
    ))
    
    print("\n" + "="*70)
    print("a) Valid Emails (using filter() with lambda)")
    print("="*70)
    print(f"Valid emails: {valid_emails}")
    
    # b) Use list comprehension to extract domain names
    # Domain is the part between @ and the TLD
    domains = [email.split('@')[1].split('.')[0] for email in valid_emails]
    
    print("\n" + "="*70)
    print("b) Domain Names (using list comprehension)")
    print("="*70)
    print(f"Domains: {domains}")
    
    # c) Construct dictionary with domain frequency count
    domain_frequency = {}
    for domain in domains:
        domain_frequency[domain] = domain_frequency.get(domain, 0) + 1
    
    print("\n" + "="*70)
    print("c) Domain Frequency Dictionary")
    print("="*70)
    print(f"Domain Frequency: {domain_frequency}")
    
    print("\nDetailed frequency:")
    for domain, count in domain_frequency.items():
        print(f"  {domain}: {count} occurrence(s)")

if __name__ == "__main__":
    main()
