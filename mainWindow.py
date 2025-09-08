from PyQt6.QtWidgets import QApplication , QLabel , QLineEdit , QPushButton , QGridLayout , QWidget,\
    QMainWindow , QTableWidget , QTableWidgetItem , QDialog , QVBoxLayout , QComboBox , QToolBar , QStatusBar , QMessageBox
    
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QAction , QIcon , QCursor
import sys
import mysql.connector

class DataBase():
    def __init__(self , host = "localhost" , user = "root" , password = "root123" , database = "university"):
        self.host = host
        self.user = user
        self.password = password
        self.database = database

    def connect(self):
        connection = mysql.connector.connect(
            host=self.host , 
            user=self.user , 
            password=self.password , 
            database=self.database)
        return connection

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Student Management System")
        self.setWindowIcon(QIcon("image/home.png"))
        self.resize(414 , 400)
        self.move(100 , 200)

        file = self.menuBar().addMenu("&File")
        help = self.menuBar().addMenu("&Help")
        edit = self.menuBar().addMenu("&Edit")

        add_student_action = QAction(QIcon("image/add.png"),"Add student" , self)
        add_student_action.triggered.connect(self.insert)
        file.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        file.addAction(add_student_action)

        add_about_action = QAction("About" , self)
        help.addAction(add_about_action)
        help.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        add_edit_action = QAction(QIcon("image/search.png"),"Id Search" , self)
        add_edit_action.triggered.connect(self.search)
        edit.addAction(add_edit_action)
        edit.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        add_name_action = QAction(QIcon("image/search_person.png"),"Name Search" , self)
        add_name_action.triggered.connect(self.name_search)
        edit.addAction(add_name_action)

        add_course_action = QAction(QIcon("image/course.png"),"Course Search" , self)
        add_course_action.triggered.connect(self.course_data_search)
        edit.addAction(add_course_action)

        toolbar = QToolBar()
        toolbar.setMovable(True)
        toolbar.addAction(add_student_action)
        toolbar.addAction(add_edit_action)
        self.addToolBar(toolbar)

        self.statusbar = QStatusBar()
        self.setStatusBar(self.statusbar)

        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(("Id" , "Name" , "Course" , "Mobile"))
        self.table.verticalHeader().setVisible(False)
        self.table.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.setCentralWidget(self.table)

        self.table.cellClicked.connect(self.cell_clicked)
    
    def cell_clicked(self):
        try:
            record_edit_button = QPushButton("Edit record")
            record_edit_button.clicked.connect(self.record_edit)

            delete_button = QPushButton("Delete Record")
            delete_button.clicked.connect(self.delete_record)
        
            
            children = self.findChildren(QPushButton)
            if children:
                for child in children:
                    self.statusbar.removeWidget(child)

            self.statusbar.addWidget(record_edit_button)
            self.statusbar.addWidget(delete_button)
            record_edit_button.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
            delete_button.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        except(AttributeError):
            error = ErrorDialog()
            error.exec()

    def loadData(self):
        connection = DataBase().connect()
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM students")
        result = cursor.fetchall()
        self.table.setRowCount(0)

        for row_number , row_data in enumerate(result):
            self.table.insertRow(row_number)
            for column_number , data in enumerate(row_data):
                self.table.setItem(row_number , column_number , QTableWidgetItem(str(data)))
        
        cursor.close()
        connection.close()

        value = QLabel(f"Total student number is : {row_number + 1}")
        total_value = self.findChildren(QLabel)
        for child in total_value:
            self.statusbar.removeWidget(child)
        self.statusbar.addWidget(value)

    def insert(self):
        dialog = InsertDialog() 
        dialog.exec()
    
    def search(self):
        sd = SearchDialog()
        sd.exec()
    
    def name_search(self):
        ns = NameSearchDialog()
        ns.exec()

    def course_data_search(self):
        cs = CourseDialog()
        cs.exec()

    def record_edit(self):
        try:
            record = RecordDialog()
            record.exec()
        except(AttributeError):
            error = ErrorDialog()
            error.exec()
    def delete_record(self):
        try:
            delete = DeleteDialog()
            delete.exec()
        except(AttributeError):
             error = ErrorDialog()
             error.exec()
        
class InsertDialog(QDialog):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Add Student Data")
        self.setWindowIcon(QIcon("image/add_person.png"))
        self.resize(250 , 250)
        self.move(1030 , 200)

        vlayout = QVBoxLayout()

        self.student_name = QLineEdit()
        self.student_name.setPlaceholderText("Name")

        self.student_combo = QComboBox()
        item = ["Biology" , "Math" , "Physics" , "Chemistry"]
        self.student_combo.addItems(item)
        self.student_combo.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.student_mobile = QLineEdit()
        self.student_mobile.setPlaceholderText("Mobile Number")

        submit_button = QPushButton("Submit")
        submit_button.clicked.connect(self.add_student)
        submit_button.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        vlayout.addWidget(self.student_name)
        vlayout.addWidget(self.student_combo)
        vlayout.addWidget(self.student_mobile)
        vlayout.addWidget(submit_button)
        
        self.setLayout(vlayout)

    def add_student(self):
        name = self.student_name.text().title()
        course = self.student_combo.itemText(self.student_combo.currentIndex())
        mobile = self.student_mobile.text()

        if (name != "" and course != "" and mobile != ""):
                
            connection = DataBase().connect()
            cursor = connection.cursor()
            cursor.execute("INSERT INTO students (name , course , mobile) VALUES (%s, %s, %s)",
                                    (name , course , mobile))
            connection.commit()
            cursor.close()
            connection.close()
            main_window.loadData()
            str_success = SuccessfulDialog()
            str_success.exec()

        else :
            str_error = ErrorDialog()
            str_error.exec()

class SearchDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Search Student info")
        self.setWindowIcon(QIcon("image/search_person.png"))
        self.resize(250 , 250)
        self.move(1030 , 200)

        vlayout = QVBoxLayout()

        self.id_search = QLineEdit()
        self.id_search.setPlaceholderText("Enter ID")
        vlayout.addWidget(self.id_search)

        search_button = QPushButton("Search")
        search_button.clicked.connect(self.info_search)
        search_button.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        vlayout.addWidget(search_button)

        self.setLayout(vlayout)

    def info_search(self):
        student_info = self.id_search.text()
        if student_info.strip():
            self.info_table = InfoTable()
            self.info_table.info_data(student_info)
            self.info_table.show()
        if (student_info == ""):
            self.error = ErrorDialog()
            self.error.exec()

class NameSearchDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Search Student info")
        self.setWindowIcon(QIcon("image/face.png"))
        self.resize(250 , 250)
        self.move(1030 , 200)

        vlayout = QVBoxLayout()

        self.st_name = QLineEdit()
        self.st_name.setPlaceholderText("Enter the name")
        vlayout.addWidget(self.st_name)

        st_button = QPushButton("Search")
        st_button.clicked.connect(self.name_info_search)
        st_button.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        vlayout.addWidget(st_button)

        self.setLayout(vlayout)

    def name_info_search(self):
        student_name = self.st_name.text().title()
        if (student_name != ""):
            self.name_info_table = InfoTable()
            self.name_info_table.name_info(student_name)
            self.name_info_table.show()
        if (student_name == ""):
            self.error = ErrorDialog()
            self.error.exec()

class CourseDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Course Search")
        self.setWindowIcon(QIcon("image/course.png"))
        self.resize(250 , 250)
        self.move(1030 , 200)

        vlayout = QVBoxLayout()

        self.course_search = QLineEdit()
        self.course_search.setPlaceholderText("Enter the course")
        vlayout.addWidget(self.course_search)

        course_search_button = QPushButton("Search")
        course_search_button.clicked.connect(self.course)
        course_search_button.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        vlayout.addWidget(course_search_button)

        self.setLayout(vlayout)

    def course(self):
        course_name = self.course_search.text().title()
        if (course_name != ""):
            self.course_info = InfoTable()
            self.course_info.course_data(course_name)
            self.course_info.show()
        if (course_name == ""):
            self.error = ErrorDialog()
            self.error.exec()

class ErrorDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ERROR!")
        self.setWindowIcon(QIcon("image/error.png"))
        self.resize(150 , 40)
        self.move(1030 , 500)

        vlayout = QVBoxLayout()

        self.error = QLabel("PLEASE ENTER PROPERLY")
        vlayout.addWidget(self.error)
        self.setLayout(vlayout)

class SuccessfulDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("SUCCESSFUL")
        self.setWindowIcon(QIcon("image/check.png"))
        self.resize(150 , 40)
        self.move(1030 , 500)

        vlayout = QVBoxLayout()

        self.successful = QLabel("ENTER SUCCESSFULLY")
        vlayout.addWidget(self.successful)
        self.setLayout(vlayout)

class RecordDialog(QDialog):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Update Student Data")
        self.setWindowIcon(QIcon("image/edit.png"))
        self.resize(250 , 250)
        self.move(1030 , 200)

        vlayout = QVBoxLayout()

        index = main_window.table.currentRow()

        # To get student id
        self.st_id = main_window.table.item(index , 0)

        # To get student name
        st_name = main_window.table.item(index , 1).text()
        self.student_name = QLineEdit(st_name)
        self.student_name.setPlaceholderText("Name")

        # To get selected course
        st_combo = main_window.table.item(index , 2).text()
        self.student_combo = QComboBox()
        item = ["Biology" , "Math" , "Physics" , "Chemistry"]
        self.student_combo.addItems(item)
        self.student_combo.setCurrentText(st_combo)
        self.student_combo.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        # To get student mobile number
        st_mobile = main_window.table.item(index , 3).text()
        self.student_mobile = QLineEdit(st_mobile)
        self.student_mobile.setPlaceholderText("Mobile Number")

        submit_button = QPushButton("Update")
        submit_button.clicked.connect(self.update_student)
        submit_button.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        vlayout.addWidget(self.student_name)
        vlayout.addWidget(self.student_combo)
        vlayout.addWidget(self.student_mobile)
        vlayout.addWidget(submit_button)
        
        self.setLayout(vlayout)

    def update_student(self):
        
        try :
            name = self.student_name.text().title()
            course = self.student_combo.itemText(self.student_combo.currentIndex())
            mobile = self.student_mobile.text()
            id = self.st_id.text()
            if (id != "" and name != "" and course != "" , mobile != ""):
                connection = DataBase().connect()
                cursor = connection.cursor()
                cursor.execute("UPDATE students SET name = %s , course = %s , mobile = %s WHERE id = %s",
                            (name , course , mobile , id))
                connection.commit()
                cursor.close()
                connection.close()
                main_window.loadData()
                successful = SuccessfulDialog()
                successful.exec()
            else:
                error = ErrorDialog()
                error.exec()
        except(any):
            error = ErrorDialog()
            error.exec()

class DeleteDialog(QDialog):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Delete Data")
        self.setWindowIcon(QIcon("image/delete.png"))
        
        glayout = QGridLayout()

        message = QLabel("Are you sure you wont to delete?")

        yes = QPushButton("Yes")
        yes.clicked.connect(self.delete_info)

        no = QPushButton("No")
        no.clicked.connect(self.no)

        glayout.addWidget(message , 0 , 0 , 1 , 2)
        glayout.addWidget(yes , 1 , 0)
        glayout.addWidget(no , 1 , 1)

        self.setLayout(glayout)

    def delete_info(self):
        try:
            index = main_window.table.currentRow()
            id = main_window.table.item(index , 0).text()
            name = main_window.table.item(index , 1).text()
            course = main_window.table.item(index , 2).text()
            mobile = main_window.table.item(index , 3).text()

            connection = DataBase().connect()
            cursor = connection.cursor()
            cursor.execute("DELETE FROM students WHERE name = %s AND id = %s AND course = %s AND mobile = %s" , (name , id , course , mobile))
            connection.commit()
            cursor.close()
            connection.close()
            main_window.loadData()

            self.close()
            d_massage = QMessageBox()
            d_massage.setWindowTitle("Successful")
            d_massage.setWindowIcon(QIcon("image/check.png"))
            d_massage.setText("Deleted Successfully")
            d_massage.exec()
        except(AttributeError):
            self.close()
            error = QMessageBox()
            error.setWindowTitle("Error")
            error.setWindowIcon(QIcon("image/error.png"))
            error.setText("Selected Item Properly!")
            error.exec()
    def no(self):
        self.close()

class InfoTable(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Selected student info")
        self.setWindowIcon(QIcon("image/icon.png"))
        self.resize(414 , 400)
        self.move(562 , 200)

        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(("Id" , "Name" , "Course" , "Mobile"))
        self.table.verticalHeader().setVisible(False)
        self.setCentralWidget(self.table)

        self.status = QStatusBar()
        self.setStatusBar(self.status)

    def info_data(self , student_id):
        self.id = student_id
        connection = DataBase().connect()
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM students WHERE id = %s" , (self.id,))
        result = cursor.fetchall()
        self.table.setRowCount(0)

        for row_num , row_data in enumerate(result):
            self.table.insertRow(row_num)
            for col_num , data in enumerate(row_data):
                self.table.setItem(row_num , col_num , QTableWidgetItem(str(data)))
        cursor.close()
        connection.close()
    
    def name_info(self , student_name):
        try:
            self.name = student_name
            connection = DataBase().connect()
            cursor = connection.cursor()
            cursor.execute("SELECT * FROM students WHERE name = %s" , (self.name,))
            result = cursor.fetchall()
            self.table.setRowCount(0)

            for row_num , row_data in enumerate(result):
                self.table.insertRow(row_num)
                for col_num , col_data in enumerate(row_data):
                    self.table.setItem(row_num , col_num , QTableWidgetItem(str(col_data)))
            cursor.close()
            connection.close()
            
            value = QLabel(f"Total student of same name : {row_num + 1}")
            self.status.addWidget(value)
        except(UnboundLocalError):
            value = QLabel(f"There are no student in name of {self.name}")
            self.status.addWidget(value)

    def course_data(self , course_name):
        try:
            self.c_name = course_name
            connection = DataBase().connect()
            cursor = connection.cursor()
            cursor.execute("SELECT * FROM students WHERE course = %s" , (self.c_name,))
            result = cursor.fetchall()
            self.table.setRowCount(0)

            for row_num , row_data in enumerate(result):
                self.table.insertRow(row_num)
                for col_num , data in enumerate(row_data):
                    self.table.setItem(row_num , col_num , QTableWidgetItem(str(data)))
            cursor.close()
            connection.close()

            value = QLabel(f"Total number of student enroll in {self.c_name} is : {row_num + 1}")
            self.status.addWidget(value)
        except(UnboundLocalError): 
            value = QLabel(f"{self.c_name} course if not available")
            self.status.addWidget(value)


app = QApplication(sys.argv)
main_window = MainWindow()
main_window.show()
main_window.loadData()
sys.exit(app.exec())