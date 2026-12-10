num = ['Zero', 'One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine']
num_once = ['Ten', 'Eleven', 'Twelve', 'Thirteen', 'Fourteen', 'Fifteen', 'Sixteen', 'Seventeen', 'Eighteen', 'Nineteen']
num_tens = ['Twenty', 'Thirty', 'Forty', 'Fifty', 'Sixty', 'Seventy', 'Eighty', 'Ninety']
user_input = int(input('Enter a number to convert in to words: '))


if user_input >= 20:
    word_tens = user_input // 10
    word_tens -= 2

    word_once = user_input % 10

    print(num_tens[word_tens] + ' ' + num[word_once])

elif user_input >= 10:
    user_input -= 10
    print(num_once[user_input])

else:
    print(num[user_input])
