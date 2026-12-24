# Bug Life Cycle Documentation

## 1. Introduction

A software bug is a defect that causes incorrect or unexpected application behaviour.

The Bug Life Cycle is the process of identifying, reporting, assigning, fixing, retesting and closing software defects.

## 2. Objective

To understand and practically implement the Bug Life Cycle using the Student Management System.

## 3. Bug Life Cycle Stages

| Status | Description |
|---|---|
| New | Tester identifies and reports a defect |
| Assigned | Defect is assigned to a developer |
| Open | Developer accepts and analyses the defect |
| In Progress | Developer works on the defect |
| Fixed | Developer implements the correction |
| Retesting | Tester tests the corrected functionality |
| Verified | Tester confirms the defect is resolved |
| Closed | Defect is officially closed |
| Reopened | Defect still exists after retesting |
| Rejected | Reported defect is not accepted |
| Duplicate | Defect has already been reported |
| Deferred | Defect is postponed to a future release |
| Not a Bug | Behaviour matches the requirements |

## 4. Bug Life Cycle Diagram

```mermaid
flowchart TD
    A[New] --> B{Defect Review}
    B --> C[Assigned]
    B --> D[Rejected]
    B --> E[Duplicate]
    B --> F[Deferred]
    B --> G[Not a Bug]
    C --> H[Open]
    H --> I[In Progress]
    I --> J[Fixed]
    J --> K[Retesting]
    K --> L{Test Result}
    L -->|Pass| M[Verified]
    M --> N[Closed]
    L -->|Fail| O[Reopened]
    O --> C
    F --> C
```

## 5. Roles and Responsibilities

### Tester
- Identify and reproduce defects.
- Prepare bug reports.
- Determine defect severity.
- Perform retesting and regression testing.
- Verify and close resolved defects.

### Developer
- Analyse reported defects.
- Identify the root cause.
- Implement corrections.
- Update defect status.

### Project Manager
- Review reported defects.
- Determine defect priority.
- Assign defects to developers.
- Monitor defect resolution.

## 6. Practical Implementation

Application: Student Management System

- Frontend: HTML, CSS and JavaScript
- Backend: Python and FastAPI
- Database: SQLite
- Testing: Pytest and Postman
- Version Control: GitHub
- Deployment: Render

## 7. Conclusion

The Bug Life Cycle ensures that software defects are systematically identified, reported, tracked, resolved and verified to improve software quality.
