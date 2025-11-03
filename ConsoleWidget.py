from PyQt5 import QtCore, QtWidgets
import pandas as pd
import os


class PandasModel(QtCore.QAbstractTableModel):
    def __init__(self, df = pd.DataFrame(), parent=None):
        QtCore.QAbstractTableModel.__init__(self, parent=parent)
        self._df = df

    def headerData(self, section, orientation, role=QtCore.Qt.DisplayRole):
        if role != QtCore.Qt.DisplayRole:
            return QtCore.QVariant()

        if orientation == QtCore.Qt.Horizontal:
            try:
                return self._df.columns.tolist()[section]
            except (IndexError, ):
                return QtCore.QVariant()
        elif orientation == QtCore.Qt.Vertical:
            try:
                # return self.df.index.tolist()
                return self._df.index.tolist()[section]
            except (IndexError, ):
                return QtCore.QVariant()

    def data(self, index, role=QtCore.Qt.DisplayRole):
        if role != QtCore.Qt.DisplayRole:
            return QtCore.QVariant()

        if not index.isValid():
            return QtCore.QVariant()

        return QtCore.QVariant(str(self._df.ix[index.row(), index.column()]))

    def setData(self, index, value, role):
        row = self._df.index[index.row()]
        col = self._df.columns[index.column()]
        if hasattr(value, 'toPyObject'):
            # PyQt4 gets a QVariant
            value = value.toPyObject()
        else:
            # PySide gets an unicode
            dtype = self._df[col].dtype
            if dtype != object:
                value = None if value == '' else dtype.type(value)
        self._df.set_value(row, col, value)
        return True

    def rowCount(self, parent=QtCore.QModelIndex()): 
        return len(self._df.index)

    def columnCount(self, parent=QtCore.QModelIndex()): 
        return len(self._df.columns)

    def sort(self, column, order):
        colname = self._df.columns.tolist()[column]
        self.layoutAboutToBeChanged.emit()
        self._df.sort_values(colname, ascending= order == QtCore.Qt.AscendingOrder, inplace=True)
        self._df.reset_index(inplace=True, drop=True)
        self.layoutChanged.emit()


class Widget(QtWidgets.QWidget):
    folder = "/Users/joycesfolder/Desktop/validation set"
    logs = os.listdir(folder)
    if ".DS_Store" in logs:
        logs.remove(".DS_Store")
    index = -1

    phase = "Start"
    school = "forFeatureEngineer"
    coder = "joyce-Feb07_DT_FP"

    filename = "ph{}-{}-{}.csv".format(phase, school, coder)

    outfile = open(os.path.join("/Users/joycesfolder/Desktop", filename), "w+")
    outfile.write("index,filename,Numerical_Representation,Contextual_Representation,Strategy_Orientation,Outcome_Orientation,Data_Transformation,X\n")
    outfile.close()

    codes = dict((x, [0, 0, 0, 0, 0, 0, 0, 0]) for x in logs)

    def __init__(self, parent=None):
        QtWidgets.QWidget.__init__(self, parent=None)
        self.resize(1200, 800)

        vLayout = QtWidgets.QVBoxLayout(self)
        hLayout = QtWidgets.QHBoxLayout()

        self.numericalRepresentation_box = QtWidgets.QCheckBox("Numerical Representation", self)
        hLayout.addWidget(self.numericalRepresentation_box)
        self.contextualRepresentation_box = QtWidgets.QCheckBox("Contextual Representation", self)
        hLayout.addWidget(self.contextualRepresentation_box)
        self.strategyOrientation_box = QtWidgets.QCheckBox("Strategy Orientation", self)
        hLayout.addWidget(self.strategyOrientation_box)
        self.outcomeOrientation_box = QtWidgets.QCheckBox("Outcome Orientation", self)
        hLayout.addWidget(self.outcomeOrientation_box)
        self.dataTransformation_box = QtWidgets.QCheckBox("Data Transformation", self)
        hLayout.addWidget(self.dataTransformation_box)
        #self.uncodable_box = QtWidgets.QCheckBox("X", self)
        #hLayout.addWidget(self.uncodable_box)
        # self.boredom_box = QtWidgets.QCheckBox("Boredom", self)
        # hLayout.addWidget(self.boredom_box)
        # self.rushing_box = QtWidgets.QCheckBox("Rushing", self)
        # hLayout.addWidget(self.rushing_box)
        # self.reflection_box = QtWidgets.QCheckBox("Reflection", self)
        # hLayout.addWidget(self.reflection_box)

        self.next_clip = QtWidgets.QPushButton("Next Clip", self)
        hLayout.addWidget(self.next_clip)
        vLayout.addLayout(hLayout)

        self.pandasTv = QtWidgets.QTableView(self)
        vLayout.addWidget(self.pandasTv)

        self.next_clip.clicked.connect(self.load_next_clip)
        self.pandasTv.setSortingEnabled(True)

    def load_next_clip(self):
        # store previous checks
        if self.index > -1:
            if self.numericalRepresentation_box.isChecked():
                self.codes[self.logs[self.index]][0] += 1
            if self.contextualRepresentation_box.isChecked():
                self.codes[self.logs[self.index]][1] += 1
            if self.strategyOrientation_box.isChecked():
                self.codes[self.logs[self.index]][2] += 1
            if self.outcomeOrientation_box.isChecked():
                self.codes[self.logs[self.index]][3] += 1
            if self.dataTransformation_box.isChecked():
                self.codes[self.logs[self.index]][4] += 1
            # if self.uncodable_box.isChecked():
            #    self.codes[self.logs[self.index]][5] += 1
            # if self.boredom_box.isChecked():
            #     self.codes[self.logs[self.index]][6] += 1
            # if self.rushing_box.isChecked():
            #     self.codes[self.logs[self.index]][7] += 1
            # if self.reflection_box.isChecked():
            #     self.codes[self.logs[self.index]][8] += 1

            outfile = open(os.path.join("/Users/joycesfolder/Desktop", self.filename), "a")
            outfile.write("{},{},{},{},{},{},{}\n".format(self.index, self.logs[self.index],
                                                                      self.codes[self.logs[self.index]][0],
                                                                      self.codes[self.logs[self.index]][1],
                                                                      self.codes[self.logs[self.index]][2],
                                                                      self.codes[self.logs[self.index]][3],
                                                                      #self.codes[self.logs[self.index]][4],
                                                                      # self.codes[self.logs[self.index]][5],
                                                                      # self.codes[self.logs[self.index]][6],
                                                                      # self.codes[self.logs[self.index]][7],
                                                                      self.codes[self.logs[self.index]][4]))
            outfile.close()

        # check if end of list
        if self.index > len(self.logs) - 2:
            sys.exit()

        # increment index
        self.index += 1

        # display next clip
        self.setWindowTitle(self.logs[self.index])

        df = pd.read_csv(os.path.join(self.folder, self.logs[self.index]))
        df.drop(df.columns[[0, 1, 2, 4, 10]], axis=1, inplace=True)
        model = PandasModel(df)
        self.pandasTv.setModel(model)


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    w = Widget()
    w.show()
    sys.exit(app.exec_())
