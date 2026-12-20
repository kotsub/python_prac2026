import asyncio


async def squarer(edt_x):
    return edt_x ** 2


async def doubler(edt_x):
    return edt_x * 2


async def main(edt_values):
    edt_values = await asyncio.gather(
        squarer(edt_values[0]), squarer(edt_values[1])
    )
    edt_values = await asyncio.gather(
        doubler(edt_values[0]), doubler(edt_values[1])
    )
    print(edt_values)


if __name__ == '__main__':
    edt_values = [2, 3]
    asyncio.run(main(edt_values))
