c  = readmatrix('fondo.csv');       % counts in each second
dt = 10;                            % interval width (s)
M  = floor(numel(c)/dt);            % number of intervals
n  = sum(reshape(c(1:M*dt), dt, M), 1);

mu = mean(n);  s2 = var(n);
fprintf('mean = %.2f, variance = %.2f\n', mu, s2);
fprintf('variance/mean = %.2f\n', s2/mu);

k = 0:max(n);
P = exp(-mu) .* mu.^k ./ factorial(k);      % Poisson
histogram(n, 'BinMethod', 'integers', ...
    'Normalization', 'probability');
hold on;  plot(k, P, 'o-');
xlabel('counts per interval');  ylabel('relative frequency');
