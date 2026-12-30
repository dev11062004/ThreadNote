-- Apply to a freshly migrated, empty notebook.
INSERT INTO notes(id,title,title_key,content) VALUES
(1,'Field notebook','field notebook','A place for observations that are still becoming ideas.

## How I use this notebook
- Capture a question in my own words.
- Connect it to something I already know.
- Come back with a better question.

Start with [[Learning loops]] or explore [[Garden paths]].'),
(2,'Learning loops','learning loops','Feedback turns an observation into an experiment. I use [[Small experiments]] to test one assumption at a time.'),
(3,'Garden paths','garden paths','A useful garden has more than one entrance. Follow [[Small experiments]] for a practical example.'),
(4,'Small experiments','small experiments','Keep each experiment small enough to repeat. Record what changed in the [[Field notebook]].'),
(5,'Open questions','open questions','What makes a connection worth keeping? I want to revisit this when I write [[Serendipity]].');
INSERT INTO tags(id,name) VALUES (1,'fieldwork'),(2,'learning'),(3,'practice');
INSERT INTO note_tags VALUES (1,1),(1,2),(2,2),(3,1),(4,3),(5,2);
INSERT INTO links VALUES (1,2),(1,3),(2,4),(3,4),(4,1);
INSERT INTO pending_links VALUES (5,'serendipity');
