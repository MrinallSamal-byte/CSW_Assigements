emails = ["test@gmail.com", "hello123", "abc.org", "world@yahoo.com"]

valid_emails = list(filter(lambda x: '@' in x and (x.endswith('.com') or x.endswith('.org')), emails))
print(f"Valid Emails: {valid_emails}")

domains = [email.split('@')[1].split('.')[0] for email in valid_emails]
print(f"Domains: {domains}")

domain_frequency = {domain: domains.count(domain) for domain in set(domains)}
print(f"Domain Frequency: {domain_frequency}")
