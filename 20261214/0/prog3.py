import asyncio

edt_evsnd = asyncio.Event()
edt_evmid0 = asyncio.Event()
edt_evmid1 = asyncio.Event()


async def snd():
    edt_evsnd.set()
    print('snd: generated evsnd')


async def mid(edt_k):
    await edt_evsnd.wait()
    print('mid: received evsnd')

    if edt_k == 0:
        edt_evmid0.set()
    else:
        edt_evmid1.set()

    print(f'mid: generated evmid{edt_k}')


async def rcv():
    await edt_evmid0.wait()
    print('rcv: received evmid0')
    await edt_evmid1.wait()
    print('rcv: received evmid1')


async def main():
    edt_task1 = asyncio.create_task(rcv())
    edt_task2 = asyncio.create_task(mid(1))
    edt_task3 = asyncio.create_task(mid(0))
    edt_task4 = asyncio.create_task(snd())
    await asyncio.gather(edt_task1, edt_task2, edt_task3, edt_task4)


if __name__ == '__main__':
    asyncio.run(main())
