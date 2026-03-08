/*
 * ================================================
 *   Student Record System in C
 *   Structures + File I/O
 *   by Shravani
 * ================================================
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX_STUDENTS 100
#define FILENAME "students.dat"

/* ── STRUCTURE DEFINITION ── */
typedef struct {
    int    id;
    char   name[50];
    int    age;
    char   branch[30];
    float  marks[5];       /* 5 subjects */
    float  percentage;
    char   grade;
} Student;

/* ── UTILITY FUNCTIONS ── */

float calcPercentage(float marks[], int n) {
    float total = 0;
    for (int i = 0; i < n; i++) total += marks[i];
    return total / n;
}

char calcGrade(float percentage) {
    if (percentage >= 90) return 'O';   /* Outstanding */
    if (percentage >= 75) return 'A';
    if (percentage >= 60) return 'B';
    if (percentage >= 50) return 'C';
    if (percentage >= 40) return 'D';
    return 'F';
}

void printDivider() {
    printf("  ────────────────────────────────────────────────\n");
}

void printHeader() {
    printf("\n");
    printf("  ╔══════════════════════════════════════════════╗\n");
    printf("  ║        STUDENT RECORD SYSTEM                 ║\n");
    printf("  ║        Structures & File I/O in C            ║\n");
    printf("  ║        by Shravani                           ║\n");
    printf("  ╚══════════════════════════════════════════════╝\n\n");
}

void printMenu() {
    printf("  ┌──────────────────────────────────────────┐\n");
    printf("  │  MENU                                    │\n");
    printf("  │                                          │\n");
    printf("  │  1. Add Student Record                   │\n");
    printf("  │  2. Display All Records                  │\n");
    printf("  │  3. Search by ID                         │\n");
    printf("  │  4. Search by Name                       │\n");
    printf("  │  5. Update Record                        │\n");
    printf("  │  6. Delete Record                        │\n");
    printf("  │  7. Display Topper                       │\n");
    printf("  │  8. Display Statistics                   │\n");
    printf("  │  0. Exit                                 │\n");
    printf("  │                                          │\n");
    printf("  └──────────────────────────────────────────┘\n\n");
}

void printStudent(Student *s) {
    printf("  ┌─────────────────────────────────────────────┐\n");
    printf("  │  ID     : %-5d                              │\n", s->id);
    printf("  │  Name   : %-35s │\n", s->name);
    printf("  │  Age    : %-3d                               │\n", s->age);
    printf("  │  Branch : %-30s │\n", s->branch);
    printf("  │  Marks  : %.1f | %.1f | %.1f | %.1f | %.1f   │\n",
           s->marks[0], s->marks[1], s->marks[2], s->marks[3], s->marks[4]);
    printf("  │  %%      : %.2f%%                            │\n", s->percentage);
    printf("  │  Grade  : %c                                 │\n", s->grade);
    printf("  └─────────────────────────────────────────────┘\n");
}

/* ── FILE OPERATIONS ── */

int loadRecords(Student students[]) {
    FILE *fp = fopen(FILENAME, "rb");
    if (!fp) return 0;
    int count = 0;
    while (fread(&students[count], sizeof(Student), 1, fp) == 1)
        count++;
    fclose(fp);
    return count;
}

void saveRecords(Student students[], int count) {
    FILE *fp = fopen(FILENAME, "wb");
    if (!fp) { printf("  Error: Cannot open file!\n"); return; }
    fwrite(students, sizeof(Student), count, fp);
    fclose(fp);
}

/* ── CRUD OPERATIONS ── */

void addStudent(Student students[], int *count) {
    if (*count >= MAX_STUDENTS) {
        printf("  Error: Maximum student limit reached!\n");
        return;
    }

    Student s;
    printf("\n  ── ADD STUDENT ──────────────────────────────\n");
    printf("  Enter ID     : "); scanf("%d", &s.id);

    /* Check duplicate ID */
    for (int i = 0; i < *count; i++) {
        if (students[i].id == s.id) {
            printf("  Error: ID %d already exists!\n", s.id);
            return;
        }
    }

    printf("  Enter Name   : "); scanf(" %[^\n]", s.name);
    printf("  Enter Age    : "); scanf("%d", &s.age);
    printf("  Enter Branch : "); scanf(" %[^\n]", s.branch);

    printf("  Enter marks for 5 subjects:\n");
    char *subjects[] = {"Math", "Physics", "Chemistry", "CS", "English"};
    for (int i = 0; i < 5; i++) {
        printf("    %s : ", subjects[i]);
        scanf("%f", &s.marks[i]);
        if (s.marks[i] < 0 || s.marks[i] > 100) {
            printf("  Error: Marks must be between 0 and 100!\n");
            return;
        }
    }

    s.percentage = calcPercentage(s.marks, 5);
    s.grade = calcGrade(s.percentage);

    students[*count] = s;
    (*count)++;
    saveRecords(students, *count);

    printf("\n  ✓ Student added successfully!\n");
    printStudent(&s);
}

void displayAll(Student students[], int count) {
    printf("\n  ── ALL RECORDS (%d students) ─────────────────\n", count);
    if (count == 0) { printf("  No records found.\n"); return; }

    printf("  %-5s %-20s %-4s %-12s %-8s %s\n",
           "ID", "Name", "Age", "Branch", "Percent", "Grade");
    printDivider();
    for (int i = 0; i < count; i++) {
        printf("  %-5d %-20s %-4d %-12s %-8.2f %c\n",
               students[i].id, students[i].name, students[i].age,
               students[i].branch, students[i].percentage, students[i].grade);
    }
    printDivider();
}

void searchByID(Student students[], int count) {
    int id;
    printf("\n  Enter ID to search: "); scanf("%d", &id);
    for (int i = 0; i < count; i++) {
        if (students[i].id == id) {
            printf("\n  ✓ Record Found:\n");
            printStudent(&students[i]);
            return;
        }
    }
    printf("  ✗ No record found with ID %d.\n", id);
}

void searchByName(Student students[], int count) {
    char name[50];
    printf("\n  Enter Name to search: "); scanf(" %[^\n]", name);
    int found = 0;
    for (int i = 0; i < count; i++) {
        if (strstr(students[i].name, name) != NULL) {
            if (!found) printf("\n  ✓ Records Found:\n");
            printStudent(&students[i]);
            found++;
        }
    }
    if (!found) printf("  ✗ No record found with name '%s'.\n", name);
}

void updateRecord(Student students[], int count) {
    int id;
    printf("\n  Enter ID to update: "); scanf("%d", &id);
    for (int i = 0; i < count; i++) {
        if (students[i].id == id) {
            printf("  Record found. Enter new details:\n");
            printf("  Name   : "); scanf(" %[^\n]", students[i].name);
            printf("  Age    : "); scanf("%d", &students[i].age);
            printf("  Branch : "); scanf(" %[^\n]", students[i].branch);
            printf("  Marks for 5 subjects:\n");
            char *subjects[] = {"Math","Physics","Chemistry","CS","English"};
            for (int j = 0; j < 5; j++) {
                printf("    %s : ", subjects[j]);
                scanf("%f", &students[i].marks[j]);
            }
            students[i].percentage = calcPercentage(students[i].marks, 5);
            students[i].grade = calcGrade(students[i].percentage);
            saveRecords(students, count);
            printf("\n  ✓ Record updated successfully!\n");
            printStudent(&students[i]);
            return;
        }
    }
    printf("  ✗ No record found with ID %d.\n", id);
}

void deleteRecord(Student students[], int *count) {
    int id;
    printf("\n  Enter ID to delete: "); scanf("%d", &id);
    for (int i = 0; i < *count; i++) {
        if (students[i].id == id) {
            char confirm;
            printf("  Delete '%s'? (y/n): ", students[i].name);
            scanf(" %c", &confirm);
            if (confirm == 'y' || confirm == 'Y') {
                for (int j = i; j < *count - 1; j++)
                    students[j] = students[j+1];
                (*count)--;
                saveRecords(students, *count);
                printf("  ✓ Record deleted successfully!\n");
            } else {
                printf("  Deletion cancelled.\n");
            }
            return;
        }
    }
    printf("  ✗ No record found with ID %d.\n", id);
}

void displayTopper(Student students[], int count) {
    if (count == 0) { printf("  No records available.\n"); return; }
    int top = 0;
    for (int i = 1; i < count; i++)
        if (students[i].percentage > students[top].percentage)
            top = i;
    printf("\n  🏆 TOPPER:\n");
    printStudent(&students[top]);
}

void displayStats(Student students[], int count) {
    if (count == 0) { printf("  No records available.\n"); return; }
    float total = 0, highest = students[0].percentage, lowest = students[0].percentage;
    int gradeCount[6] = {0};
    char grades[] = {'O','A','B','C','D','F'};

    for (int i = 0; i < count; i++) {
        total += students[i].percentage;
        if (students[i].percentage > highest) highest = students[i].percentage;
        if (students[i].percentage < lowest)  lowest  = students[i].percentage;
        for (int g = 0; g < 6; g++)
            if (students[i].grade == grades[g]) gradeCount[g]++;
    }

    printf("\n  ── STATISTICS ───────────────────────────────\n");
    printf("  Total Students  : %d\n", count);
    printf("  Average %%       : %.2f%%\n", total / count);
    printf("  Highest %%       : %.2f%%\n", highest);
    printf("  Lowest  %%       : %.2f%%\n", lowest);
    printf("\n  Grade Distribution:\n");
    for (int g = 0; g < 6; g++)
        printf("    Grade %c : %d student(s)\n", grades[g], gradeCount[g]);
    printDivider();
}

/* ── MAIN ── */
int main() {
    Student students[MAX_STUDENTS];
    int count = loadRecords(students);
    int choice;
    char again;

    printHeader();
    printf("  Loaded %d existing record(s) from file.\n\n", count);

    do {
        printMenu();
        printf("  Enter choice (0-8): ");
        scanf("%d", &choice);
        printf("\n");

        switch (choice) {
            case 1: addStudent(students, &count);         break;
            case 2: displayAll(students, count);          break;
            case 3: searchByID(students, count);          break;
            case 4: searchByName(students, count);        break;
            case 5: updateRecord(students, count);        break;
            case 6: deleteRecord(students, &count);       break;
            case 7: displayTopper(students, count);       break;
            case 8: displayStats(students, count);        break;
            case 0:
                printf("  Goodbye! — Shravani\n\n");
                return 0;
            default:
                printf("  Invalid choice!\n");
        }

        printf("\n  Press Enter to continue...");
        getchar(); getchar();

    } while (1);

    return 0;
}
