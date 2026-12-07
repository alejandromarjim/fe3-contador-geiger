c  = readmatrix('fondo.csv');       % cuentas en cada segundo
dt = 10;                            % anchura del intervalo (s)
M  = floor(numel(c)/dt);            % numero de intervalos
n  = sum(reshape(c(1:M*dt), dt, M), 1);

mu = mean(n);  s2 = var(n);
fprintf('media = %.2f, varianza = %.2f\n', mu, s2);
fprintf('varianza/media = %.2f\n', s2/mu);

k = 0:max(n);
P = exp(-mu) .* mu.^k ./ factorial(k);      % Poisson
histogram(n, 'BinMethod', 'integers', ...
    'Normalization', 'probability');
hold on;  plot(k, P, 'o-');
xlabel('cuentas por intervalo');  ylabel('frecuencia relativa');
