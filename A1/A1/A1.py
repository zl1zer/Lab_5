<<<<<<< HEAD
def shorten_text(text):
    while '(' in text:
        left = text.rfind('(')
        right = text.find(')', left)
      
        if right == -1:
            break
            
        text = text.replace(text[left:right + 1], '')
    
    while '  ' in text:
        text = text.replace('  ', ' ')
    text = text.replace(' .', '.').replace(' ,', ',').strip()
    
    return text


source_text = "Падал (куда он там падал) прошлогодний (значит очень старый) снег (а почему не дождь) () ((()))."
result = shorten_text(source_text)

print("Исходный текст:", source_text)
print("Укороченный текст:", result)

=======
def shorten_text(text):
    while '(' in text:
        left = text.rfind('(')
        right = text.find(')', left)
      
        if right == -1:
            break
            
        text = text.replace(text[left:right + 1], '')
    
    while '  ' in text:
        text = text.replace('  ', ' ')
    text = text.replace(' .', '.').replace(' ,', ',').strip()
    
    return text


source_text = "Падал (куда он там падал) прошлогодний (значит очень старый) снег (а почему не дождь) () ((()))."
result = shorten_text(source_text)

print("Исходный текст:", source_text)
print("Укороченный текст:", result)

>>>>>>> ed129ce (Добавил ответ на задание А1)
