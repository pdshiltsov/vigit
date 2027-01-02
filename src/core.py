def cursor_move(cursor, limit, key):
    if key == ord("j"):
        if cursor + 1 < limit:
            cursor += 1
                    
    elif key == ord("k"):
        if cursor > 0:
            cursor -= 1

    return cursor


# class Core:
#     def __init__(self, commands):
#         self.commands = commands

    
    
