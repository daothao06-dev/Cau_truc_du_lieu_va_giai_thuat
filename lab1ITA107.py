def bai_1():
    def snippet_1(n):
        total = 0   #1
        for i in range(n):
            total = total + 1   #2
        return total
    print(snippet_1(99))
    #Độ phức tạp: O(n)
    #T(n) = 1+n+2 = n+3 =>O(n)
    #Vòng lặp for chạy n lần, mỗi lần chỉ có 1 phép gán và cộng nên độ phức tạp là O(n).

    def snippet_2(n):
        count = 0   #1
        for i in range(n):  #n
            for j in range(n):  #n
                count += 1  #2
        return count
    print(snippet_2(5))
    #Độ phức tạp: O(n^2)
    #T(n) = 1+n*n+2 = n^2+3 =>O(n^2)
    #Vì có 2 vong lặp for lồng nhau và mỗi vòng chạy n lần, mỗi lần chỉ có 1 phép gán/cộng nên độ phức tạp là O(n^2).

    def snippet_3(n):
        count = 0   #1
        while n > 0:  #log n
            n = n//2  #2
            count +=1   #2
        return count
    print(snippet_3(16))
    #Độ phức tạp: O(log n)
    #T(n) = 1+log n+2+2 = log n+5 =>O(log n)
    #Vì vòng lặp while chia đôi n cho đến khi n<=1 và số lần khoảng n^1/2, mỗi lần chỉ có 1 phép gán/cộng nên độ phức tạp là O(log n).
    
    def constant_work(): 
        x = 1   #1
        y = 2   #1
        z = x + y   #2
        return z 
    #Độ phức tạp: O(1)
    #T(n) = 1+1+2 = 4 =>O(1)
    def snippet_4(n):   
        for i in range(n):  #n
            constant_work()
    print(snippet_4(5))
    #Độ phức tạp: O(n)
    #T(n) = O(1)*n = O(n)
    #Vì vòng lặp for mỗi lần chạy n lần và gọi hàm constant_work() n lần nên tổng thời gian tỉ lê tuyến tính với n (O(n*1)= O(n)) và độ phức tạp là O(n).
bai_1()
def bai_2():
    def snippet_5(n): 
        total = 0   #1
        for i in range(n):  #n
            for j in range(i):  #n 
                total += 1  #2 
        return total
    print(snippet_5(10))
    #Độ phức tạp: O(n^2)
    #T(n) = 1+n*n+2 = n^2+3 =>O(n^2)
    #Vì có 2 vòng lặp for lồng nhau và mỗi vòng chạy n lần,tổng sô lần lặp là n(n-1)/2, mỗi lần chỉ có 1 phép gán/cộng nên độ phức tạp là O(n^2).
    
    def snippet_6(n): 
        k = 1   #1
        total = 0   #1
        while k < n:    #log n
            for i in range(n):  #n 
                total += 1  #2 
            k = k * 2   #2 
        return total
    print(snippet_6(10))
    #Độ phức tạp: O(n log n)
    #T(n) = 1+1+log n*n+2+2 = n log n+6 =>O(n log n)
    #Vì vòng lặp while và for lồng nhau, số lằn lặp của vòng while là log n và vòng for lặp n lần nên tổng số lần = log n*n và độ phức tạp là O(n log n).
    
    def snippet_7(aaa): 
        count = 0   #1
        for x in aaa:   #list aaa có n phần tử
            if x in aaa:  
                count += 1  #2
        return count
    aaa = [2, 4, 6, 8, 10, 12]
    print(snippet_7(aaa)) 
    #Độ phức tạp: O(n^2)
    #T(n) = 1+n*n+2 = n^2+3 => O(n^2)
    #Vì list aaa có n phần tử nên vòng lặp for lặp n lần và x in aaa phải duyệt cả list, từ đó thời gian lặp là n*n nên độ phức tạp là O(n^2).

    def snippet_8(aaa): 
        s = set(aaa)    #Thay list = set =>O(n)
        count = 0   #1
        for x in aaa:   #n 
            if x in s:  # =>O(1) 
                count += 1  #2 
        return count 
    aaa = [2, 4, 6, 8, 10, 12]
    print(snippet_8(aaa))
    #Độ phức tạp: O(n)
    #T(n) = O(n)+1+O(n)+O(1)= = 2*O(n)+O(1)+1 =>O(n)
    #Vì tạo set từ list aaa chứa n phần tử mất thời gian là O(n)và vòng lặp for lặp n lần kết hợp với x in s duyệt set, nên độ phức tạp là O(n).
bai_2()
def bai_3():
    import time
    import random
   
    def two_sum_quadratic(arr, target):
        n = len(arr)    #1
        for i in range(n):  #n
            for j in range(i + 1, n):   #n
                if arr[i] + arr[j] == target:   #O(1)
                    return (i, j)
        return None
    #Độ phức tạp: O(n^2)
    #T(n) = 1+n*n+O(1) = n^2+O(1)+1 = O(n^2)+O(1)+1 => O(n^2)
    #Vì có 2 vòng lặp for lồng nhau và mỗi vòng chạy n lần, if kiểm tra tổng của mọi cặp phần từ trong mảng nên độ phức tạp là O(1), từ đó độ phức tạp của hàm là O(n^2).

    def two_sum_linear(arr, target):
        seen = {}   #1 
        for i in range(len(arr)):   #n
            complement = target - arr[i]    #2
            if complement in seen:  #O(1)
                return (seen[complement], i)
            seen[arr[i]] = i    #1
        return None
    #Độ phức tạp: O(n)
    #T(n) = 1+n+2+O(1)+1 = n+O(1)+4 =>O(n)
    #Vì vòng lặp for duyệt từng phần từ trong mảng, if kiểm tra dictionary tức thời nên độ phức tạp là O(1), từ đó độ phức tạp của hàm là O(n).
    
    print("===== TEST TWO SUM =====")
    
    arr_test = [2, 4, 6, 8, 10, 12]
    target_test = 10
    print("\nMảng:", arr_test)
    print("Target:", target_test)

    print("\nKết quả O(n^2):")
    print(two_sum_quadratic(arr_test, target_test))

    print("\nKết quả O(n):")
    print(two_sum_linear(arr_test, target_test))

    
    print("\n===== SO SÁNH THỜI GIAN =====")
    
    arr = list(range(100000))
    random.shuffle(arr)
    target = arr[123] + arr[9876]
    start = time.time()
    result_linear = two_sum_linear(arr, target)
    end = time.time()
    print("\nKết quả O(n):", result_linear)
    print("O(n) time:", end - start, "s")

    small_arr = arr[:5000]
    small_target = small_arr[10] + small_arr[20]
    start = time.time()
    result_quadratic = two_sum_quadratic(small_arr, small_target)
    end = time.time()
    print("\nKết quả O(n^2):", result_quadratic)
    print("O(n^2) time:", end - start, "s")
bai_3()

