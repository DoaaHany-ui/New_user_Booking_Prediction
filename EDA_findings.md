# EDA key findings

1. Target: 58.3% of users did not book (NDF) and 29.2% booked in the US. The other 10 classes share only 12.5%. The smallest class is PT with 217 users (0.1%).

2. Class imbalance: a model that always says 'NDF' would be right 58.3% of the time, so accuracy alone is misleading. Use a stratified split, per-class results and NDCG@5.

3. Age: 42% of ages are missing. Users with a known age booked 54.6% of the time, users with a missing age booked 24.0%. Median age is 33 for users who booked and 34 for users who did not. Among destinations, the youngest group is ES (median 32) and the oldest is GB (median 35).

4. Days before sign-up: 99.9% of users signed up on the same day they were first active, so this column is almost constant and carries very little signal. Median is 0 day(s) for users who booked and 0 for users who did not.

5. Categorical features with the biggest booking-rate gaps (groups with at least 1,000 users; overall rate is 41.7%):
- signup_flow: highest booking rate is '3' (63.6%), lowest is '1' (16.1%), gap 47.5 points
- affiliate_channel: highest booking rate is 'seo' (45.7%), lowest is 'content' (14.1%), gap 31.5 points
- age_is_missing: highest booking rate is '0' (54.6%), lowest is '1' (24.0%), gap 30.6 points
- first_device_type: highest booking rate is 'Mac Desktop' (47.2%), lowest is 'Android Phone' (25.5%), gap 21.6 points
- signup_app: highest booking rate is 'Web' (43.8%), lowest is 'Android' (22.6%), gap 21.2 points

6. Language vs most common non-US destination (languages with 200+ such users): en -> FR.

7. Time: booking rate by sign-up year: 2010: 57.5%, 2011: 54.6%, 2012: 45.0%, 2013: 40.8%, 2014: 38.2%. Sign-ups per year: 2010: 2,788, 2011: 11,775, 2012: 39,462, 2013: 82,960, 2014: 76,466.

8. Calendar: most accounts are created in month 6, fewest in month 11. Booking rate by day of week is highest on Wed (42.0%) and lowest on Fri (41.3%).

9. Strongest link to destination (Cramer's V): age_is_missing (0.307), gender (0.122), age (0.100), signup_app (0.065). Weakest: dac_dayofweek (0.007), tfa_dayofweek (0.007), days_active_before_signup (0.000). Rule of thumb: below about 0.05 is a very weak link.

10. Redundant numeric features (correlation 0.9 or more): dac_year & tfa_year (1.00). One of each pair can be dropped.

11. Train vs test: train accounts were created from 2010-01 to 2014-06, test accounts from 2014-07 to 2014-09. Age is missing for 42.3% of train users and 47.0% of test users. Most different features: tfa_month (79.5%), dac_month (79.5%), tfa_year (64.2%). Categories that appear in test but never in train: signup_method (23 rows), signup_flow (4 rows), language (1 rows), first_browser (3 rows).

12. Leakage check: 'date_first_booking' and 'id' were already dropped by the cleaning notebook. Columns left are known at sign-up time, so no target leakage is visible.

13. Validation warning: train and test cover different time periods (train up to mid-2014, test from July to September 2014). A random 80/20 split of train is therefore more optimistic than the real test set. Year features such as dac_year and tfa_year may not generalize, and tfa_year/dac_year are redundant with each other.

14. Encoding warning: some categories appear in test but never in train, so the encoder must ignore unknown categories (for example OneHotEncoder(handle_unknown='ignore')).