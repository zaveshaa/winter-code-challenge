#include <stdio.h>
#include <stdlib.h>

int cmp(const void *a, const void *b) {
    long long arg1 = *(const long long *)a;
    long long arg2 = *(const long long *)b;
    if (arg1 < arg2) return -1;
    if (arg1 > arg2) return 1;
    return 0;
}

int upper_bound(const long long *arr, int n, long long x) {
    int left = 0;
    int right = n;
    while (left < right) {
        int mid = left + (right - left) / 2;
        if (arr[mid] <= x) {
            left = mid + 1;
        } else {
            right = mid;
        }
    }
    return left;
}

int main() {
    int n, q;
    if (scanf("%d %d", &n, &q) != 2) {
        return 0;
    }

    long long *a = (long long *)malloc(n * sizeof(long long));
    for (int i = 0; i < n; i++) {
        scanf("%lld", &a[i]);
    }

    qsort(a, n, sizeof(long long), cmp);

    long long *pref = (long long *)malloc((n + 1) * sizeof(long long));
    pref[0] = 0;
    for (int i = 0; i < n; i++) {
        pref[i + 1] = pref[i] + a[i];
    }

    for (int i = 0; i < q; i++) {
        int k;
        long long x;
        scanf("%d %lld", &k, &x);

        int valid_count = upper_bound(a, n, x);

        if (valid_count < k) {
            printf("-1\n");
        } else {
            long long sum_k = pref[valid_count] - pref[valid_count - k];
            long long swaps = (long long)k * x - sum_k;
            printf("%lld\n", swaps);
        }
    }

    free(a);
    free(pref);
    return 0;
}

