// Student Management System

let students = [
    { name: "Atharva", marks: 85 },
    { name: "Ritesh", marks: 72 },
    { name: "Sravani", marks: 91 },
    { name: "Satvik", marks: 65 }
];

function calculateGrade(marks) {
    if (marks >= 90) {
        return "A+";
    } else if (marks >= 80) {
        return "A";
    } else if (marks >= 70) {
        return "B";
    } else if (marks >= 60) {
        return "C";
    } else {
        return "Fail";
    }
}

console.log("STUDENT RESULTS");

for (let student of students) {
    console.log(
        student.name +
        " | Marks: " + student.marks +
        " | Grade: " + calculateGrade(student.marks)
    );
}

let total = 0;

for (let student of students) {
    total += student.marks;
}

let average = total / students.length;

console.log("Average Marks:", average);