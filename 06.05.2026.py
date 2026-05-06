import threading 
import time
import asyncio
from rich.console import Console
from multiprocessing import Pool, cpu_count


console = Console(highlight=False)

def processing1(order_id):
    time.sleep(2)
    total = 0
    for i in range(200000):
        total += ((i**2) % 97) 
    console.print(f"Процесс {order_id}: {total}")
    
def sync_proc1():
    print(f"{"-"*25} SYNC-PROCESSING {"-"*25}")
    start = time.time()
    for i in range(5):
        processing1(i)
    print(f"Sync-процесс выполнен за: {time.time()-start}\n")

def threading_proc():
    print(f"{"-"*25} THREADING PROCESSING {"-"*25}")
    threads = [] 
    start = time.time()
    for i in range(5):
        thread = threading.Thread(target=processing1, args=(i, ))
        thread.start()
        threads.append(thread)
    for t in threads:
        t.join()
    print(f"Threading процесс выполнен за: {time.time()-start}\n")

def processing2(n):
    total = 0
    for i in range(7_000_000):
        total += ((i * n) % 97) ** 3
        total ^= (i * 1234567) % 89123
    print(f"Процесс {n}: {total}")

def sync_proc2():
    print(f"{"-"*25} SYNC-PROCESSING {"-"*25}")
    start = time.time()
    for i in range(7):
        processing2(i)
    print(f"Sync-процесс выполнен за: {time.time()-start}\n")

def multi_proc():
    print(f"{"-"*25} MULTIPROCESSING {"-"*25}")
    start = time.time()
    with Pool(cpu_count()) as p:
        p.map_async(processing2, [i for i in range(7)])
        p.close()
        p.join()
        print(f"Multiprocessing выполнен за {time.time() - start}")

def cpu_task(user_id):
    total = 0
    for i in range(500_000):
        total += (i*user_id)%121
    return total

async def processing3(user_id):
    await asyncio.sleep(2)
    total = await asyncio.to_thread(cpu_task, user_id)
    return total

async def async_proc():
    tasks = [processing3(i) for i in range(1, 11)]
    results = await asyncio.gather(*tasks)
    return results

def universal(task_id): 
    time.sleep(1)
    total=0
    for i in range(1_000_000):
        total += (((i**2)*69)% 57)**9
    time.sleep(1)
    console.print(f"Процесс {task_id}: {total}")

def uni_sync():
    print(f"{"-"*25} SYNC-PROCESSING {"-"*25}")
    start = time.time()
    for i in range(5):
        universal(i)
    print(f"Sync-процесс выполнен за: {time.time()-start}\n")


def uni_threading():
    threads = []
    print(f"{"-"*25} THREADING PROCESSING {"-"*25}")
    start = time.time()
    for i in range(5):
        th = threading.Thread(target=universal, args=(i,))
        th.start()
        threads.append(th)
    for t in threads:
        t.join()
    print(f"Threading процесс выполнен за: {time.time()-start}\n")

def uni_multiprocessing():
    print(f"{"-"*25} MULTIPROCESSING {"-"*25}")
    start = time.time()
    with Pool(cpu_count()) as p:
        p.map_async(universal, [i for i in range(5)])
        p.close()
        p.join()
        print(f"Multiprocessing выполнен за {time.time() - start}")


if __name__ == '__main__':
    console.rule("[bold cyan]Часть 1 - Threading")
    sync_proc1()
    threading_proc()
    console.rule("[bold cyan]Часть 2 - Multiprocessing")
    sync_proc2()
    multi_proc()
    console.rule("[bold cyan]Часть 3 - Async")
    start = time.time()
    results = asyncio.run(async_proc())
    for i, res in enumerate(results, 1):
        print(f"Процесс {i}: {res}")
    print(f"ASYNC PROCESSING выполнен за {time.time() - start}")
    console.rule("[bold cyan]Часть 4 - Смешанный сценарий ")
    uni_sync()
    uni_threading()
    uni_multiprocessing()
     