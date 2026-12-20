import asyncio

edt_q1 = asyncio.Queue()
edt_q2 = asyncio.Queue()


async def prod():
    for edt_i in range(5):
        edt_value = f'value_{edt_i}'
        await edt_q1.put(edt_value)
        print(f'prod: put {edt_value} to q1')
        await asyncio.sleep(1)


async def mid():
    while True:
        edt_value = await edt_q1.get()
        print(f'mid: got {edt_value} from q1')
        await edt_q2.put(edt_value)
        print(f'mid: put {edt_value} to q2')


async def cons():
    while True:
        edt_value = await edt_q2.get()
        print(f'cons: got {edt_value} from q2')


async def main():
    edt_task1 = asyncio.create_task(prod())
    edt_task2 = asyncio.create_task(mid())
    edt_task3 = asyncio.create_task(cons())
    await edt_task1
    # При завершении asyncio.run() отменит оставшиеся задания.


if __name__ == '__main__':
    asyncio.run(main())
