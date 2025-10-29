#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <math.h>

int main(void) {
    long long N = 1000000;  // 샘플 개수
    long long inside = 0;   // 원 내부 점 개수
    double x, y;
    
    srand((unsigned int)time(NULL));  // 난수 시드 설정

    for (long long i = 0; i < N; i++) {
        x = (double)rand() / RAND_MAX;  // 0 ~ 1 난수
        y = (double)rand() / RAND_MAX;

        if (x * x + y * y <= 1.0)
            inside++;
    }

    double pi_est = 4.0 * inside / N;
    printf("총 점 개수: %lld\n", N);
    printf("π 근사값: %.6f\n", pi_est);
    printf("절대 오차: %.6f\n", fabs(pi_est - M_PI));

    return 0;
}