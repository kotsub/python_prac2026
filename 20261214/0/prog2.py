import asyncio


async def doubler(edt_x):
    return edt_x * 2


async def squarer(edt_x):
    return edt_x ** 2


async def main(edt_values):
    async with asyncio.TaskGroup() as edt_group:
        edt_task1 = edt_group.create_task(squarer(edt_values[0]))
        edt_task2 = edt_group.create_task(squarer(edt_values[1]))

    edt_values = [edt_task1.result(), edt_task2.result()]

    async with asyncio.TaskGroup() as edt_group:
        edt_task1 = edt_group.create_task(doubler(edt_values[0]))
        edt_task2 = edt_group.create_task(doubler(edt_values[1]))

    print([edt_task1.result(), edt_task2.result()])


if __name__ == '__main__':
    edt_values = [2, 3]
    asyncio.run(main(edt_values))
