print("Seja muito bem-vindo ao quiz de P!")
anwser_user = input("Quer começar? (S/N) ")
print(anwser_user)

if anwser_user != "S":
    quit()

print("Começando...")
print("Quem é melhor jogador da história?\n(a) Pelé\n(b) Maradona\n(c) Messi\n(d) Cristiano Ronaldo")
anwser_1 = input("Resposta: ")

if anwser_1 == "a":
    print("Correto!")