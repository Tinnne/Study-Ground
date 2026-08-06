# Write your MySQL query statement below
WITH borrow_count AS (
    SELECT 
        book_id, 
        count(*) AS current_borrowers
    FROM borrowing_records
    WHERE return_date IS NULL
    GROUP BY book_id
)
SELECT 
    l.book_id, 
    l.title, 
    l.author, 
    l.genre, 
    l.publication_year, 
    b.current_borrowers
FROM library_books l
LEFT JOIN borrow_count b ON l.book_id = b.book_id
WHERE l.total_copies = b.current_borrowers
ORDER BY b.current_borrowers DESC, l.title ASC