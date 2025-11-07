def caching_fibonacci():
    cache = {} #init кешу і відомі значення
    cache[0] = 0 
    cache[1] = 1

    def fibonacci(n):
        if n in cache: # перевірка чи в кеші
            return cache[n]
        result = fibonacci(n - 1) + fibonacci(n - 2) #обрахунок
        cache[n] = result
        return result

    return fibonacci