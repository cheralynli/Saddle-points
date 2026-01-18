def saddle_points(matrix):
    if len(matrix)==0:
        return []
    length= len(matrix[0])
    for d in matrix:
        if len(d)!=length:
            raise ValueError("irregular matrix")
    candidates=[]
    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            if matrix[i][j]==max(matrix[i]):
                columns=[matrix[k][j] for k in range(len(matrix))]
                if matrix[i][j]==min(columns):
                    candidates.append({"row":i+1,"column":j+1})
    return candidates