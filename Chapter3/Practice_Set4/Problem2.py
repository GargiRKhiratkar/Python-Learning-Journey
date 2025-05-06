#Que: Write a Program to fill in a letter template given below with name and date
letter = '''Dear <|Name|>,
You are Selected!
<|Date|> 
         '''
print(letter.replace("<|Name|>", "Sweety").replace("<|Date|>","24 Sept 2024"))
