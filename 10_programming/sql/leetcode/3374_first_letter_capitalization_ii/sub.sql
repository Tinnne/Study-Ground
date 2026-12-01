-- # Write your MySQL query statement below
WITH RECURSIVE split AS (
    -- 1. The Splitter
    SELECT
        content_id,
        content_text AS original_text,
        TRIM(SUBSTRING_INDEX(content_text, ' ', 1)) AS word,
        TRIM(SUBSTRING(content_text, LENGTH(SUBSTRING_INDEX(content_text, ' ', 1)) + 2)) AS rest,
        1 AS pos
    FROM user_content
    UNION ALL
    SELECT
        content_id,
        original_text,
        TRIM(SUBSTRING_INDEX(rest, ' ', 1)) AS word,
        TRIM(SUBSTRING(rest, LENGTH(SUBSTRING_INDEX(rest, ' ', 1)) + 2)) AS rest,
        pos + 1 AS pos
    FROM split
    WHERE rest <> ''
),

capitalized AS (
    -- 2. The Capitalizer
    SELECT
        content_id,
        original_text,
        pos,
        CASE
            -- ONLY format as a hyphenated word if there is EXACTLY 1 hyphen
            -- and it is not at the start or end of the word.
            WHEN
                LENGTH(word) - LENGTH(REPLACE(word, '-', '')) = 1
                AND LEFT(word, 1) <> '-'
                AND RIGHT(word, 1) <> '-'
                THEN CONCAT(
                    UPPER(LEFT(SUBSTRING_INDEX(word, '-', 1), 1)),
                    LOWER(SUBSTRING(SUBSTRING_INDEX(word, '-', 1), 2)),
                    '-',
                    UPPER(LEFT(SUBSTRING_INDEX(word, '-', -1), 1)),
                    LOWER(SUBSTRING(SUBSTRING_INDEX(word, '-', -1), 2))
                )
            -- For ALL other words (normal words, double hyphens, multiple hyphens):
            -- Just capitalize the first character and lowercase the rest.
            ELSE CONCAT(UPPER(LEFT(word, 1)), LOWER(SUBSTRING(word, 2)))
        END AS word
    FROM split
)

-- 3. The Assembler
SELECT
    content_id,
    original_text,
    TRIM(GROUP_CONCAT(word ORDER BY pos SEPARATOR ' ')) AS converted_text
FROM capitalized
GROUP BY content_id, original_text
ORDER BY content_id;
