x_string= ['a','b','c','d','e','f','g','h']
y_string= [1,2,3,4,5,6,7,8]
def chess_desk(new_matrix):            #функция доска
    return_matrix= []
class Board:
    def __init__(self):
        self.matrix = []                        #пустая матрица
        for i in range(8):                      #доска 8 на 8
            row = []
            for j in range(8):
                row.append(None)
            self.matrix.append(row)
    def get_cell(self, coordinate):          #поиск координат
        x_index = x_string.index(coordinate[0])
        y_index = y_string.index(int(coordinate[1]))
        return(self.matrix[x_index][y_index])
    def set_cell(self, coordinate, value):
        x_index = x_string.index(coordinate[0])
        y_index = y_string.index(int(coordinate[1]))
        self.matrix[x_index][y_index] = value
    def check_coordinates(self,coordinate):          #проверка наличия и правильности координат
        if coordinate[0] in x_string and int(coordinate[1]) in y_string:
            return True
        else:
            return False








