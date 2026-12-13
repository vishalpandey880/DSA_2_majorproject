
#include <iostream>
#include <vector>
using namespace std;

// Node of Linked List
class Node {
public:
    int data;
    Node* next;

    Node(int value) {
        data = value;
        next = NULL;
    }
};

// Method 1: Brute Force
bool bruteForce(Node* head) {
    Node* temp = head;

    int count = 0;

    while (temp != NULL) {
        count++;

        if (count > 1000) {
            return true;
        }

        temp = temp->next;
    }

    return false;
}

// Method 2: Visitor Method
bool visitorMethod(Node* head) {
    vector<Node*> visited;

    Node* temp = head;

    while (temp != NULL) {

        for (int i = 0; i < visited.size(); i++) {
            if (visited[i] == temp) {
                return true;
            }
        }

        visited.push_back(temp);

        temp = temp->next;
    }

    return false;
}

// Method 3: Floyd's Cycle Detection
bool floydMethod(Node* head) {
    Node* slow = head;
    Node* fast = head;

    while (fast != NULL && fast->next != NULL) {

        slow = slow->next;
        fast = fast->next->next;

        if (slow == fast) {
            return true;
        }
    }

    return false;
}

// Function to call all three methods
void checkCycle(Node* head) {

    cout << "Brute Force: ";

    if (bruteForce(head))
        cout << "Cycle Detected" << endl;
    else
        cout << "No Cycle" << endl;


    cout << "Visitor Method: ";

    if (visitorMethod(head))
        cout << "Cycle Detected" << endl;
    else
        cout << "No Cycle" << endl;


    cout << "Floyd's Method: ";

    if (floydMethod(head))
        cout << "Cycle Detected" << endl;
    else
        cout << "No Cycle" << endl;
}

// Main Function
int main() {

    // Creating Linked List
    Node* head = new Node(10);
    Node* second = new Node(20);
    Node* third = new Node(30);
    Node* fourth = new Node(40);

    head->next = second;
    second->next = third;
    third->next = fourth;

    // Creating Cycle
    fourth->next = second;

    // Call the function
    checkCycle(head);

    return 0;
}
