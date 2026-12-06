# Notion synchronization fields and relationship views

Status: Complete
Created: 2026-12-06
Related specification: 0002-learning-lab-system.md

## Request and outcome

Make the existing Learning Lab relationships easy to inspect and prepare Learning Log for recoverable synchronization.

## Scope

Only the existing Learning Lab databases: add Session ID and Source Links to Learning Log if absent; add Relationship Map and Needs Activities view tabs to Learning Goals if absent. Preserve all existing properties, content, and views. No learning entries are created by this setup.

## Intended changes

1. Fetch current schemas, views, and DSL guidance.
2. Check names and types before applying additive schema changes.
3. Create the two views with verified data source IDs and relation filters.
4. Record returned configurations and links.

## Acceptance criteria

- Learning Log exposes Session ID and Source Links as rich text.
- Relationship Map shows Goal, Domain, Builds, Practice, and Reading and Courses.
- Needs Activities matches goals with all three activity relations empty.
- Setup can be resumed without creating duplicate fields or views.

## Validation plan

Inspect current and returned schema/view configurations; query the new views where supported. Do not create fake learning records to test them.

## Results

- Fetched all five database schemas and checked existing view names before mutation.
- Added Session ID and Source Links to Learning Log as rich text; confirmed their live schema before the first sync.
- Created Relationship Map: `view://42ef1ae9-4152-817d-bfd2-000cf39ec1a3`.
- Created Needs Activities: `view://42ef1ae9-4152-811d-aac6-000cef144f46`.
- Returned view configuration showed the intended columns and an AND filter requiring all three activity relations to be empty.
- Both view queries succeeded and returned empty results, consistent with no actual goal records being present. Existing fields/views/content were preserved; no sample records were created for validation.

## Scope changes

None.
