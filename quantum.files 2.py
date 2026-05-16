while True:



    number = int(input("put a number which ends with 5 in its end digit"))

    akhiri_digit = number % 10

    if akhiri_digit == 5:
        phela_digit = number // 10
        vibhag_1 = phela_digit * (phela_digit + 1)
        ans_text = str(vibhag_1) + "25"
        print(" the perfect square of this number according to vedic sutra ->", ans_text)


    else:
        print("error: bro before going too beyond this please enter the correct number!")
  
