# Data dictionary: Prakash Coaching Centre

All data is synthetic (seeded generator), created for training. Names, companies and figures are fictional.

## Files
- `p124_batches.csv`
- `p124_students.csv`
- `p124_attendance.csv`
- `p124_subjects.csv`
- `p124_test_scores.csv`

## batches (6 rows)
| Column | Type | Example | Links to |
|---|---|---|---|
| batch_id | text | BAT0001 |  |
| batch_name | text | Class 8 A |  |
| faculty | text | Suresh Nair |  |

## students (210 rows)
| Column | Type | Example | Links to |
|---|---|---|---|
| student_id | text | STU0001 |  |
| student_name | text | Anaya Nair |  |
| batch_id | text | BAT0002 | batches.batch_id |

## attendance (1260 rows)
| Column | Type | Example | Links to |
|---|---|---|---|
| student_id | text | STU0001 | students.student_id |
| month | text | 2026-06 |  |
| classes_held | integer | 24 |  |
| classes_attended | integer | 20 |  |

## subjects (3 rows)
| Column | Type | Example | Links to |
|---|---|---|---|
| subject_id | text | SUB0001 |  |
| subject | text | Maths |  |

## test_scores (3780 rows)
| Column | Type | Example | Links to |
|---|---|---|---|
| student_id | text | STU0001 | students.student_id |
| subject_id | text | SUB0001 | subjects.subject_id |
| subject | text | Maths |  |
| test_date | date | 2026-06-15 |  |
| max_marks | integer | 100 |  |
| marks | integer | 81 |  |

## Where to look for each brief question
| Question | Data |
|---|---|
| 6 batches | students.batch_id; batches.batch_name |
| Subject averages and trends | test_scores.subject, marks, test_date |
| Attendance KPI | attendance.classes_attended / classes_held |
