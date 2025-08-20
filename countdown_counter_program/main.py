import time



try:
    while True:
        my_time = input('Enter the time in seconds: ')
        if not my_time.isdigit():
            # my_time = input('Enter the time in seconds: ')
            print('Please Enter correct time in numbers like{21,3423,8732}')
            continue
        my_time = int(my_time)
        for x in reversed(range(0,my_time)):
            seconds = x%60
            minutes = int(x / 60) %60
            hours = int(x/3600)
            print(f"{hours:02}:{minutes:02}:{seconds:02}")
            time.sleep(1)
        print("Time's Up")
except ValueError:
    print('Some Error Occured like ValueError')















