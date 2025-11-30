import math
from datetime import date



email = {
    "subject": "Project collaboration",
    "from": "Alex@company.com",
    "to": "Max@icloud.com",
    "body": "Hello Max,\n\tHere is the quarterly report.\n\tPlease review and let me know your feedback.\n\nBest,"
}


#2. Добавьте дату отправки
send_date = date.today().strftime("%Y-%m-%d")
email["date"] = send_date

print(email)


#3. Нормализуйте e-mail адреса
email["from"] = email["from"].strip().lower()
email["to"] = email["to"].strip().lower()


#4. Извлеките логин и домен отправителя
login, domain = email["from"].split("@")


#5. Создайте сокращённую версию текста
email["short_body"] = email["body"][:10] + "..."
print(email["short_body"])


#6. Списки доменов
personal_domains = list({
    'gmail.com', 'list.ru', 'yahoo.com', 'outlook.com', 'hotmail.com',
    'icloud.com', 'yandex.ru', 'mail.ru', 'list.ru', 'bk.ru', 'inbox.ru'
})
corporate_domains = list({
    'company.ru', 'corporation.com', 'university.edu',
    'organization.org', 'company.org', 'business.net'
})

print(f"Личные домены:\n{personal_domains}")
print(f"Корпоративные домены:\n{corporate_domains}")


#7. Проверьте что в списке личных и корпоративных доменов нет пересечений:
intersection = set(personal_domains) & set(corporate_domains)

if intersection:
    print(f"Пересечения доменов: {intersection}")


#8. Проверьте «корпоративность» отправителя
is_corporate = domain in corporate_domains
print(f"Is corporate sender: {is_corporate}")


#9. Соберите «чистый» текст сообщения
email["clean_body"] = email["body"].replace("\t", " ").replace("\n", " ")
print(email["clean_body"])


#10. Сформируйте текст отправленного письма
email["sent_text"] = (
    f"Кому: {email['to']}, от {email['from']}\n"
    f"Тема: {email['subject']}, дата {email['date']}\n"
    f"{email['clean_body']}"
)
print(email["sent_text"])


#11. Рассчитайте количество страниц печати
pages = math.ceil(len(email["sent_text"]) / 500)
print("Количество страниц:", pages)


#12. Проверьте пустоту темы и тела письма
is_subject_empty = not email["subject"].strip()
is_body_empty = not email["body"].strip()

print("Пустая тема письма:", is_subject_empty)
print("Пустое тело письма:", is_body_empty)

#13. Создайте «маску» e-mail отправителя
sender = email["from"]
email["masked_from"] = login[:2] + "***@" + domain
print("Маска отправителя:", email["masked_from"])


#14. Удалите из списка личных доменов
if "list.ru" in personal_domains:
    personal_domains.remove("list.ru")
if "bk.ru" in personal_domains:
    personal_domains.remove("bk.ru")
print("Личные домены:", personal_domains)

#Итоговый вывод
print(email)
print(is_corporate, pages, is_subject_empty, is_body_empty)