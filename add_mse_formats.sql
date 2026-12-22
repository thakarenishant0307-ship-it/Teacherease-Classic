-- ============================================================
-- Add Mid Semester Examination formats: MSE 1 and MSE 2
-- Run in Supabase SQL Editor (project dfkpsipqdkbrknxmtzmh).
-- Idempotent: skips insert if a global format with the same
-- name already exists.
-- ============================================================
begin;

-- MSE 1: 20 Marks (Units 1 & 2)
--   Q1 A (Unit 1): 2 questions x 1 mark  (answer 2) =  2 marks
--   Q1 B (Unit 1): 3 questions x 4 marks (answer 2) =  8 marks
--   Q2 A (Unit 2): 2 questions x 1 mark  (answer 2) =  2 marks
--   Q2 B (Unit 2): 3 questions x 4 marks (answer 2) =  8 marks
--                                             Total = 20 marks
insert into public.paper_formats (subject_id, name, total_marks, blueprint, is_active)
select
  null,
  'MSE 1 (20 Marks)',
  20,
  '[
    {"part": "A", "q_no": 1, "count": 2, "marks": 1, "unit_no": 1, "answer_count": 2},
    {"part": "B", "q_no": 1, "count": 3, "marks": 4, "unit_no": 1, "answer_count": 2},
    {"part": "A", "q_no": 2, "count": 2, "marks": 1, "unit_no": 2, "answer_count": 2},
    {"part": "B", "q_no": 2, "count": 3, "marks": 4, "unit_no": 2, "answer_count": 2}
  ]'::jsonb,
  true
where not exists (
  select 1 from public.paper_formats
  where subject_id is null and name = 'MSE 1 (20 Marks)'
);

-- MSE 2: 20 Marks (Units 4 & 5)
--   Q1 A (Unit 4): 2 questions x 1 mark  (answer 2) =  2 marks
--   Q1 B (Unit 4): 3 questions x 4 marks (answer 2) =  8 marks
--   Q2 A (Unit 5): 2 questions x 1 mark  (answer 2) =  2 marks
--   Q2 B (Unit 5): 3 questions x 4 marks (answer 2) =  8 marks
--                                             Total = 20 marks
insert into public.paper_formats (subject_id, name, total_marks, blueprint, is_active)
select
  null,
  'MSE 2 (20 Marks)',
  20,
  '[
    {"part": "A", "q_no": 1, "count": 2, "marks": 1, "unit_no": 4, "answer_count": 2},
    {"part": "B", "q_no": 1, "count": 3, "marks": 4, "unit_no": 4, "answer_count": 2},
    {"part": "A", "q_no": 2, "count": 2, "marks": 1, "unit_no": 5, "answer_count": 2},
    {"part": "B", "q_no": 2, "count": 3, "marks": 4, "unit_no": 5, "answer_count": 2}
  ]'::jsonb,
  true
where not exists (
  select 1 from public.paper_formats
  where subject_id is null and name = 'MSE 2 (20 Marks)'
);

commit;

-- Verify all active formats
select id, name, total_marks, subject_id, is_active, blueprint
from public.paper_formats
order by total_marks desc, name;
