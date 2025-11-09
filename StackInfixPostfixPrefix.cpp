#include <iostream>
#include <string>
using namespace std;

// Node structure for singly linked list
struct Node {
    char data;
    Node* next;
};

// Stack implemented using singly linked list
class Stack {
private:
    Node* top;
public:
    Stack() { top = NULL; }

    bool isEmpty() {
        return top == NULL;
    }

    void push(char value) {
        Node* newNode = new Node();
        newNode->data = value;
        newNode->next = top;
        top = newNode;
    }

    char pop() {
        if (isEmpty()) {
            cout << "Stack Underflow!" << endl;
            return -1;
        }
        Node* temp = top;
        char value = temp->data;
        top = top->next;
        delete temp;
        return value;
    }

    char peek() {
        if (isEmpty())
            return -1;
        return top->data;
    }
};

// Function to check if character is an operator
bool isOperator(char c) {
    return (c == '+' || c == '-' || c == '*' || c == '/' || c == '^');
}

// Function to check precedence of operators
int precedence(char c) {
    if (c == '^')
        return 3;
    else if (c == '*' || c == '/')
        return 2;
    else if (c == '+' || c == '-')
        return 1;
    else
        return 0;
}

// Function to reverse a string
string reverseString(string exp) {
    string rev = "";
    for (int i = exp.length() - 1; i >= 0; i--) {
        if (exp[i] == '(')
            rev += ')';
        else if (exp[i] == ')')
            rev += '(';
        else
            rev += exp[i];
    }
    return rev;
}

// Convert infix to postfix expression
string infixToPostfix(string infix) {
    Stack s;
    string postfix = "";

    for (char c : infix) {
        if (isalnum(c)) {
            postfix += c;
        }
        else if (c == '(') {
            s.push(c);
        }
        else if (c == ')') {
            while (!s.isEmpty() && s.peek() != '(') {
                postfix += s.pop();
            }
            s.pop(); // remove '('
        }
        else if (isOperator(c)) {
            while (!s.isEmpty() && precedence(s.peek()) >= precedence(c)) {
                postfix += s.pop();
            }
            s.push(c);
        }
    }

    while (!s.isEmpty()) {
        postfix += s.pop();
    }
    return postfix;
}

// Convert infix to prefix expression
string infixToPrefix(string infix) {
    string revInfix = reverseString(infix);
    string revPostfix = infixToPostfix(revInfix);
    string prefix = reverseString(revPostfix);
    return prefix;
}

int main() {
    string infix;
    cout << "Enter an infix expression: ";
    cin >> infix;

    cout << "\nInfix Expression: " << infix << endl;
    cout << "Postfix Expression: " << infixToPostfix(infix) << endl;
    cout << "Prefix Expression: " << infixToPrefix(infix) << endl;

    return 0;
}
