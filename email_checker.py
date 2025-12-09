import dns.resolver

def check_domain_mx(email):
    try:
        domain = email.split('@')[1]
    except IndexError:
        return "Некорректный email"

    try:
        answers = dns.resolver.resolve(domain, 'MX')
        if answers:
            return "домен валиден"
        else:
            return "MX-записи отсутствуют или некорректны"
    except dns.resolver.NXDOMAIN:
        return "домен отсутствует"
    except dns.resolver.NoAnswer:
        return "MX-записи отсутствуют или некорректны"
    except Exception as e:
        return f"Ошибка: {str(e)}"

if __name__ == "__main__":
    emails = [
        "example@gmail.com",
        "exampledomain.abc",
        "test@domain-without-mx.com"
    ]

    for email in emails:
        status = check_domain_mx(email)
        print(f"{email}: {status}")