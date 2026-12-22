# Graph Report - teacherease  (2026-11-06)

## Corpus Check
- Corpus is ~43,413 words - fits in a single context window. You may not need a graph.

## Summary
- 321 nodes · 656 edges · 17 communities (11 shown, 6 thin omitted)
- Extraction: 86% EXTRACTED · 14% INFERRED · 0% AMBIGUOUS · INFERRED: 95 edges (avg confidence: 0.86)
- Token cost: 2,100 input · 1,330 output

## Community Hubs (Navigation)
- React UI & Routing Architecture
- NPM Dependencies & Environment
- Question Bank & Image Storage
- Data Structures Figure Generation
- Copyright PDF Document Generator
- Synopsis Word Document Builder
- System Architecture & Workflow Diagrams
- Document Assembly & Export Pipeline
- Core Academic & Confidentiality Rules
- Meeting & Community Report Generator
- PWA Web App Manifest
- College Crest Brand Asset
- PWA 192px Icon Asset
- PWA 512px Icon Asset
- Robots Exclusion Policy

## God Nodes (most connected - your core abstractions)
1. `Fig` - 23 edges
2. `App()` - 22 edges
3. `QuestionBank()` - 20 edges
4. `react` - 17 edges
5. `supabase` - 17 edges
6. `Canvas` - 15 edges
7. `react-router-dom` - 14 edges
8. `DownloadPaper()` - 13 edges
9. `Skeleton()` - 12 edges
10. `useProfile()` - 11 edges

## Surprising Connections (you probably didn't know these)
- `Confidential Off-Screen Rendering` --rationale_for--> `DownloadPaper()`  [INFERRED]
  DIARY.md → src/pages/DownloadPaper.jsx
- `Layered System Architecture Diagram` --references--> `App()`  [INFERRED]
  fig1_architecture.png → src/App.js
- `Layered System Architecture Diagram` --references--> `DownloadPaper()`  [INFERRED]
  fig1_architecture.png → src/pages/DownloadPaper.jsx
- `College Crest and Institutional Emblem` --references--> `DownloadPaper()`  [INFERRED]
  public/clglogo.jpeg → src/pages/DownloadPaper.jsx
- `Data Structures Diagram Question Attachments Pool` --references--> `BUCKET`  [INFERRED]
  ds_question_images/a4e10001-0000-4000-8000-000000000401.png → src/lib/questionImages.js

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Core Academic Quality Constraints** — synopsis_blooms_taxonomy, synopsis_course_outcome, synopsis_json_blueprint [EXTRACTED 1.00]
- **Security and Confidentiality Architecture** — diary_offscreen_rendering, synopsis_security_definer_routines, diary_cycle_aware_non_repetition [INFERRED 0.85]
- **Visual System and Workflow Models** — fig1_architecture_diagram, fig2_workflow_diagram [EXTRACTED 1.00]

## Communities (17 total, 6 thin omitted)

### Community 0 - "React UI & Routing Architecture"
Cohesion: 0.09
Nodes (37): react, react-router-dom, App(), HomeRedirect(), DeleteSubjectDialog(), Nav(), RequireRole(), Skeleton() (+29 more)

### Community 1 - "NPM Dependencies & Environment"
Cohesion: 0.05
Nodes (44): browserslist, development, production, dependencies, html2canvas@^1.4.1, jspdf@^4.2.1, react@^19.2.7, react-dom@^19.2.7 (+36 more)

### Community 2 - "Question Bank & Image Storage"
Cohesion: 0.12
Nodes (26): Data Structures Diagram Question Attachments Pool, Question Bank Attached Figures and Technical Diagrams, ALLOWED, attachImage(), BUCKET, objectPath(), removeImage(), signedUrls() (+18 more)

### Community 3 - "Data Structures Figure Generation"
Cohesion: 0.25
Nodes (15): Fig, fig_adjacency(), fig_avl(), fig_bfs_dfs(), fig_bst_delete(), fig_btree_keys(), fig_dag(), fig_dijkstra() (+7 more)

### Community 4 - "Copyright PDF Document Generator"
Cohesion: 0.19
Nodes (9): ascii_safe(), build_listing(), draw_code_page(), front_matter(), main(), notice_page(), read(), sha256() (+1 more)

### Community 5 - "Synopsis Word Document Builder"
Cohesion: 0.10
Nodes (6): field(), figure(), heading(), logo_box(), rich(), sub()

### Community 6 - "System Architecture & Workflow Diagrams"
Cohesion: 0.26
Nodes (4): architecture(), Canvas, font(), workflow()

### Community 7 - "Document Assembly & Export Pipeline"
Cohesion: 0.16
Nodes (14): file-saver@^2.0.5, College Crest and Institutional Emblem, file-saver, toDataUrl(), buildPaperHtml(), DownloadPaper(), downloadImage(), downloadPDF() (+6 more)

### Community 8 - "Core Academic & Confidentiality Rules"
Cohesion: 0.15
Nodes (15): Literary Work Copyright Registration (SQPG), Cycle-Aware Non-Repetition, Fail-Loud Sufficiency Validation, Confidential Off-Screen Rendering, Separate Pool from Recipe, TeacherEase Project Diary, Layered System Architecture Diagram, Blueprint-Driven Paper Generation Workflow Diagram (+7 more)

### Community 10 - "Meeting & Community Report Generator"
Cohesion: 0.18
Nodes (4): bullet(), meeting(), p(), ReportDocTemplate

### Community 11 - "PWA Web App Manifest"
Cohesion: 0.25
Nodes (7): background_color, display, icons, name, short_name, start_url, theme_color

## Knowledge Gaps
- **18 isolated node(s):** `react-app`, `react-app/jest`, `Separate Pool from Recipe`, `Bloom's Taxonomy Level (BTL) Mapping`, `Course Outcome (CO) Mapping` (+13 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 116 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **6 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `react` connect `React UI & Routing Architecture` to `NPM Dependencies & Environment`, `Question Bank & Image Storage`, `Document Assembly & Export Pipeline`?**
  _High betweenness centrality (0.052) - this node is a cross-community bridge._
- **What connects `react-app`, `react-app/jest`, `Separate Pool from Recipe` to the rest of the system?**
  _18 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `React UI & Routing Architecture` be split into smaller, more focused modules?**
  _Cohesion score 0.08630952380952381 - nodes in this community are weakly interconnected._
- **Why does `react-router-dom` connect `React UI & Routing Architecture` to `NPM Dependencies & Environment`, `Question Bank & Image Storage`, `Document Assembly & Export Pipeline`?**
  _High betweenness centrality (0.043) - this node is a cross-community bridge._
- **Should `NPM Dependencies & Environment` be split into smaller, more focused modules?**
  _Cohesion score 0.05187074829931973 - nodes in this community are weakly interconnected._
- **Why does `QuestionBank()` connect `Question Bank & Image Storage` to `React UI & Routing Architecture`?**
  _High betweenness centrality (0.036) - this node is a cross-community bridge._
- **Should `Question Bank & Image Storage` be split into smaller, more focused modules?**
  _Cohesion score 0.12121212121212122 - nodes in this community are weakly interconnected._