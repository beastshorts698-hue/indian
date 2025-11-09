#include <iostream>
#include <cstring>
#include <cstdlib>
using namespace std;

struct Student {
    int id;
    char name[50];
    float cgpa;
};

// Function to add a new student
void addStudent(Student*& students, int& count) {
    count++;
    students = (Student*)realloc(students, count * sizeof(Student));

    cout << "Enter Student ID: ";
    cin >> students[count - 1].id;
    cout << "Enter Name: ";
    cin.ignore();
    cin.getline(students[count - 1].name, 50);
    cout << "Enter CGPA: ";
    cin >> students[count - 1].cgpa;
}

// Linear search by ID
int linearSearch(Student* students, int count, int id) {
    for (int i = 0; i < count; i++) {
        if (students[i].id == id)
            return i;
    }
    return -1;
}

// Binary search by ID (Array must be sorted by ID)
int binarySearch(Student* students, int left, int right, int id) {
    while (left <= right) {
        int mid = (left + right) / 2;
        if (students[mid].id == id)
            return mid;
        else if (students[mid].id < id)
            left = mid + 1;
        else
            right = mid - 1;
    }
    return -1;
}

// Bubble Sort by CGPA
void bubbleSortByCGPA(Student* students, int count, bool ascending = true) {
    for (int i = 0; i < count - 1; i++) {
        for (int j = 0; j < count - i - 1; j++) {
            if ((ascending && students[j].cgpa > students[j + 1].cgpa) ||
                (!ascending && students[j].cgpa < students[j + 1].cgpa)) {
                swap(students[j], students[j + 1]);
            }
        }
    }
}

// Selection Sort by Name
void selectionSortByName(Student* students, int count) {
    for (int i = 0; i < count - 1; i++) {
        int minIndex = i;
        for (int j = i + 1; j < count; j++) {
            if (strcmp(students[j].name, students[minIndex].name) < 0)
                minIndex = j;
        }
        swap(students[i], students[minIndex]);
    }
}

// Display all students
void displayStudents(Student* students, int count) {
    cout << "\n--- Student List ---\n";
    for (int i = 0; i < count; i++) {
        cout << "ID: " << students[i].id
             << " | Name: " << students[i].name
             << " | CGPA: " << students[i].cgpa << endl;
    }
}

// Compare search performance before and after sorting
void compareSearchPerformance(Student* students, int count, int id) {
    cout << "\n[Before Sorting] Linear Search...\n";
    int pos = linearSearch(students, count, id);
    if (pos != -1)
        cout << "Student found at position: " << pos + 1 << endl;
    else
        cout << "Student not found.\n";

    cout << "\nSorting by ID for Binary Search...\n";
    for (int i = 0; i < count - 1; i++) {
        for (int j = 0; j < count - i - 1; j++) {
            if (students[j].id > students[j + 1].id)
                swap(students[j], students[j + 1]);
        }
    }

    cout << "\n[After Sorting] Binary Search...\n";
    pos = binarySearch(students, 0, count - 1, id);
    if (pos != -1)
        cout << "Student found at position: " << pos + 1 << endl;
    else
        cout << "Student not found.\n";
}

int main() {
    Student* students = NULL;
    int count = 0, choice, id;
    bool ascending;

    do {
        cout << "\n--- Student Database Menu ---\n";
        cout << "1. Add Student\n2. Display All\n3. Search (Linear & Binary)\n";
        cout << "4. Sort by Name\n5. Sort by CGPA\n6. Exit\n";
        cout << "Enter your choice: ";
        cin >> choice;

        switch (choice) {
        case 1:
            addStudent(students, count);
            break;

        case 2:
            displayStudents(students, count);
            break;

        case 3:
            cout << "Enter ID to search: ";
            cin >> id;
            compareSearchPerformance(students, count, id);
            break;

        case 4:
            selectionSortByName(students, count);
            cout << "\nSorted by Name Alphabetically!\n";
            displayStudents(students, count);
            break;

        case 5:
            cout << "Enter 1 for Ascending, 0 for Descending CGPA Sort: ";
            cin >> ascending;
            bubbleSortByCGPA(students, count, ascending);
            cout << "\nSorted by CGPA!\n";
            displayStudents(students, count);
            break;

        case 6:
            cout << "Exiting...\n";
            break;

        default:
            cout << "Invalid choice!\n";
        }
    } while (choice != 6);

    free(students);
    return 0;
}
