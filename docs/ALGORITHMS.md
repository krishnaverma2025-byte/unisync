# Algorithms

CP-SAT searches finite legal placements subject to faculty, room, section, availability, lab, workload and configured constraints. Weighted soft penalties select among valid solutions. A feasible solution is not necessarily optimal. Independent validation gates publication.

Intervals use [start,end): adjacent classes do not overlap. Merge busy intervals, clip to search window, then return complementary gaps at least the minimum duration. Complementing the union of everyone’s busy time equals intersection of everyone’s free time. Results remain chronological; partial-group ranking is not implemented.

Meetup creation checks accepted sharing friends and present availability. Organizer is accepted; guests start invited. Guests accept or decline; acceptance rechecks their busy intervals. Only organizer/accepted members block availability. Cancellation remains organizer-only deletion. Responses lock the user row on PostgreSQL; SQLite has no equivalent row locking, and full concurrent schedule mutation safety is not verified.
