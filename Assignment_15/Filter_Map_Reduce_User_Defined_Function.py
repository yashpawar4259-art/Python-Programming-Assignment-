
def filterX(task, elements):
    result = []

    for no in elements:
        ret = task(no)

        if ret == True:
            result.append(no)

    return result


def mapX(task, elements):
    result = []

    for no in elements:
        ret = task(no)
        result.append(ret)

    return result


def reduceX(task, elements):
    ret = 0

    for no in elements:
        ret = task(ret, no)

    return ret