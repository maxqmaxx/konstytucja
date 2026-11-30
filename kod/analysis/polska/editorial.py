"""Editorial proposals for a Polish constitution, distinct from source quotations."""

PROPOSALS = []


def add(number, title, domain, verdict, change, level, sources, articles,
        poland, draft, benefit, risk, safeguards, implementation, *, starter=False):
    PROPOSALS.append(dict(id=f"P{number:02d}", title=title, domain=domain,
        verdict=verdict, change=change, level=level, inspirations=sources.split(),
        polish_articles=articles, poland=poland, draft=draft, benefit=benefit,
        risk=risk, safeguards=safeguards, implementation=implementation, starter=starter))


add(1, "Wąski rdzeń konstytucji odporny na demontaż", "ustroj", "debata", "nowe", "konstytucja",
    "A035 A034", [2, 10, 30, 32, 235],
    "Art. 235 przewiduje trudniejszy tryb zmiany części rozdziałów, lecz nie zawiera wyraźnej klauzuli wieczystej na wzór niemiecki.",
    "Zmiana Konstytucji nie może znosić godności i równości ludzi, wolnych i okresowych wyborów ani niezależnej sądowej ochrony praw. Ograniczenie to wiąże także zmianę przepisów o zmianie Konstytucji.",
    "Utrudnia wykorzystanie poprawnie przeprowadzonej poprawki do likwidacji demokracji i praw jej przeciwników.",
    "Zbyt szeroka klauzula zamrozi zwykłe wybory polityczne i da organowi kontroli nadmierną władzę nad przyszłymi pokoleniami.",
    "Zamknąć katalog do podstawowych praw i pokojowej zmiany władzy. Nie utrwalać partii, modelu podatków, religii ani konkretnej struktury urzędów. Kontrola musi być niezależna i publicznie uzasadniana.",
    "To wybór ustrojowy wymagający szerokiej zgody, a nie techniczna korekta. Niemiecki katalog chroni także federalizm; dla Polski propozycja zakłada własny, węższy katalog.")

add(2, "Proporcjonalność i godność jako wiążące reguły", "prawa", "zachowac", "jest", "konstytucja",
    "A051 A120", [8, 30, 31, 45, 77],
    "Godność, bezpośrednie stosowanie Konstytucji, konieczność ograniczeń i zakaz naruszania istoty praw już wynikają z art. 8, 30 i 31 ust. 3.",
    "Każde ograniczenie prawa wymaga wykazania legalnego celu, przydatności, konieczności oraz proporcji między korzyścią publiczną a ciężarem dla jednostki. Obowiązek uzasadnienia spoczywa na organie ograniczającym prawo.",
    "Zachowuje jeden z najważniejszych obecnych bezpieczników i ułatwia czytelne uzasadnianie ingerencji.",
    "Samo rozbudowanie formuły nie naprawi słabej kontroli sądowej. Otwarty test może być stosowany wybiórczo.",
    "Zachować obecny poziom ochrony i rozróżnić zwykłe ograniczenia od stanów nadzwyczajnych. Publikować uzasadnienia i zapewnić skuteczne odwołanie.",
    "W znacznej mierze chodzi o wykonanie istniejącej zasady. Nowe sformułowanie byłoby doprecyzowaniem, nie importem nieznanego w Polsce prawa.")

add(3, "Szybka ochrona przed nieodwracalnym naruszeniem praw", "prawa", "rekomendowane", "wzmocnienie", "konstytucja",
    "A056", [45, 77, 79],
    "Art. 79 dotyczy kontroli normy będącej podstawą ostatecznego rozstrzygnięcia. Polska ma także inne drogi sądowe; nie są one tym samym co proponowany pilny środek przeciw działaniu lub bezczynności.",
    "Każdy, komu grozi nieodwracalne naruszenie konstytucyjnego prawa przez władzę publiczną, może żądać pilnej ochrony sądu. Sąd może udzielić ochrony tymczasowej, gdy zwykły środek nie zapewnia jej na czas.",
    "Pozwala zatrzymać szkodę, zanim spóźniony korzystny wyrok stanie się bezużyteczny.",
    "Źle określony tryb może przeciążyć sądy i stać się równoległym odwołaniem od każdego niekorzystnego rozstrzygnięcia.",
    "Subsydiarność, test pilności, możliwość zabezpieczenia, filtr oczywiście bezzasadnych wniosków i kontrola instancyjna. Uregulować związek ze skargą do TK i istniejącymi zabezpieczeniami.",
    "Konstytucja gwarantuje środek; ustawy określają właściwość, terminy i obsadę. Kolumbijskie dziesięć dni jest inspiracją, nie automatycznie właściwym terminem dla każdej polskiej sprawy.", starter=True)

add(4, "Ochrona sądów i organów kontroli przed przejęciem", "ustroj", "rekomendowane", "wzmocnienie", "konstytucja",
    "A052", [173, 178, 180, 187, 190, 194, 202, 208],
    "Niezależność sądów, nieusuwalność sędziów, ostateczność orzeczeń TK, NIK i RPO są już zapisane. Art. 194 przewiduje indywidualny wybór sędziów TK na dziewięć lat bez ponownego wyboru.",
    "Zmiana organizacji sądu lub organu kontroli nie może służyć przedterminowemu usunięciu jego prawidłowo powołanych członków. Konstytucja zapewnia jawny wybór, rozłożenie kadencji i terminowe obsadzanie wakatów oraz ogłaszanie orzeczeń.",
    "Utrudnia podporządkowanie całej kontroli państwa jednej większości w krótkim czasie.",
    "Rozproszenie nominacji może wywołać blokadę. Źle napisane przepisy przejściowe mogą utrwalić także wadliwe powołania.",
    "Tryb zastępczy nie może przyznawać pełnej decyzji jednej stronie. Zapewnić ocenę prawidłowości powołania przez niezależny sąd, prawo do obrony i osobną regulację sytuacji przejściowej.",
    "RPA inspiruje niezależnością instytucji, nie całym proponowanym polskim sposobem nominacji. Szczegóły modelu i spory dotyczące obecnych nominacji wymagają odrębnej analizy prawnej.", starter=True)

add(5, "Stan nadzwyczajny z automatycznym przeglądem", "ustroj", "rekomendowane", "wzmocnienie", "konstytucja",
    "A031 A094 A114", [228, 229, 230, 231, 232, 233, 234],
    "Rozdział XI już ogranicza stany nadzwyczajne, chroni wskazane prawa i zakazuje zmiany Konstytucji w ich czasie. Stan wyjątkowy ma odrębne limity w art. 230; propozycja nie zakłada ich usunięcia.",
    "Legalność wprowadzenia i dalszego trwania stanu nadzwyczajnego podlega obowiązkowej, szybkiej kontroli niezależnego sądu. Każde przedłużenie wymaga odrębnego uzasadnienia, a środki wygasają wraz z ustaniem przesłanek.",
    "Uzupełnia kontrolę polityczną o sprawdzenie, czy wyjątkowe środki nadal są potrzebne.",
    "Nierealistyczny termin może paraliżować reakcję na wojnę. Kontrola pozorna może zaś zalegalizować trwały wyjątek.",
    "Rozróżnić wojnę, stan wyjątkowy i klęskę; zachować katalog praw chronionych i zakaz zmian ustroju. Zapewnić sądowi dostęp do materiału niejawnego oraz ciągłość działania.",
    "Nie kopiować prezydenckich pełnomocnictw Francji. Przenieść ideę kontroli, a na tle Weimaru potraktować ryzyko zawieszania praw jako ostrzeżenie.", starter=True)

add(6, "Limit kadencji bez wyjątków dla urzędującej osoby", "ustroj", "rekomendowane", "wzmocnienie", "konstytucja",
    "A078 A079 A112", [127, 235],
    "Art. 127 ust. 2 już pozwala ponownie wybrać prezydenta tylko raz. Nowością byłaby wyraźna ochrona przed pominięciem odbytych kadencji w przepisach przejściowych.",
    "Przy obliczaniu limitu sprawowania urzędu Prezydenta uwzględnia się także kadencje sprzed zmiany Konstytucji. Zmiana limitu nie może zwiększać uprawnień do ponownego wyboru osoby obecnie sprawującej urząd.",
    "Ogranicza możliwość pisania ustroju pod aktualnego przywódcę i zachowuje przewidywalność sukcesji.",
    "Niejasne reguły częściowej kadencji i zastępstwa mogą stworzyć nową lukę albo nieproporcjonalną dyskwalifikację.",
    "Wprost zdefiniować kadencję przerwaną, czasowe zastępstwo i wejście w życie. Zachować prawo do sądowej kontroli kwalifikacji wyborczej.",
    "Meksyk pokazuje bardzo restrykcyjny limit, Rosja i Rwanda w wybranych wydaniach pokazują ryzyko wyjątków. Propozycja nie obejmuje meksykańskiego zakazu każdej reelekcji.")

add(7, "Stabilny rząd usuwany przez wybór następcy", "ustroj", "zachowac", "jest", "konstytucja",
    "A037", [154, 155, 158],
    "Konstruktywne wotum nieufności już obowiązuje na podstawie art. 158. Polska nie musi go dopiero przejmować od Niemiec.",
    "Sejm może odwołać Radę Ministrów przez wybór nowego Prezesa Rady Ministrów większością ustawowej liczby posłów. Zmiana rządu następuje w procedurze zapewniającej ciągłość działania administracji.",
    "Utrudnia powstanie większości zdolnej tylko obalić rząd, ale niezdolnej powołać jego następcy.",
    "Stabilność może utrzymywać rząd nieskuteczny lub rządzący bez większości zdolnej uchwalać ustawy.",
    "Zachować kontrolę parlamentarną, jawne głosowania i istniejące ścieżki tworzenia rządu. Nie łączyć stabilności z wyłączeniem kontroli sądowej.",
    "To pozycja do zachowania w nowym tekście. Nie należy przedstawiać jej jako nowej odpowiedzi na polski brak instytucji.")

add(8, "Samorząd z pieniędzmi odpowiadającymi zadaniom", "ustroj", "rekomendowane", "wzmocnienie", "konstytucja",
    "A041 A074 A009", [3, 15, 16, 163, 165, 167, 171],
    "Domniemanie zadań samorządu, ochrona sądowa i dostosowanie dochodów do zadań są już w Konstytucji. Wzmocnienie dotyczy egzekwowania tych zasad.",
    "Przekazanie lub zwiększenie obowiązkowych zadań samorządu wymaga jawnej oceny kosztów i zapewnienia odpowiednich dochodów. Samorząd może żądać sądowej kontroli naruszenia tej gwarancji w terminie umożliwiającym wykonanie zadania.",
    "Zmniejsza ryzyko przekazywania lokalnym władzom obowiązków bez środków na ich wykonanie.",
    "Spory o wycenę mogą blokować reformy, a bogatsze wspólnoty mogą zyskać kosztem biedniejszych.",
    "Zachować mechanizm wyrównawczy, kontrolę legalności i jednolity charakter państwa. Określić obowiązki awaryjne i rozliczenie kosztów.",
    "USA i Hiszpania służą porównaniu podziału kompetencji. Nie przenosić do Polski federalizmu ani prawa gmin do secesji z Liechtensteinu.")

add(9, "Pełny obraz finansów zamiast samego limitu długu", "potencjal", "rekomendowane", "wzmocnienie", "konstytucja",
    "A057 A061 A086", [61, 202, 216, 219, 220, 227],
    "Polska ma limit 3/5 PKB w art. 216 ust. 5, budżet państwa, kontrolę NIK i zakaz określonego finansowania deficytu w NBP. Sam nowy próg liczbowy nie zastąpi przejrzystości.",
    "Informacja o finansach państwa obejmuje wszystkie podmioty i fundusze kontrolowane przez władze publiczne, z rozróżnieniem ich zobowiązań i ryzyk. Żadna forma organizacyjna nie może wyłączać publicznych wydatków i gwarancji spod kontroli parlamentarnej i niezależnego audytu.",
    "Ułatwia ocenę rzeczywistego kosztu decyzji, zobowiązań przyszłych pokoleń i wydatków przenoszonych poza budżet.",
    "Utożsamienie każdej spółki państwowej z długiem państwa zafałszuje obraz. Zbyt sztywna reguła może utrudnić reakcję na kryzys.",
    "Oddzielić ujawnienie ryzyka od automatycznego zaliczania do długu. Uzgodnić definicje statystyczne, prawo UE, ochronę tajemnic i procedurę kryzysową; zachować niezależność NBP.",
    "Pierwszy krok można zrobić ustawowo: wspólny rejestr i sprawozdanie. Konstytucyjnie chronić zakres kontroli, bez kopiowania singapurskiego weta rezerw lub arbitralnego nowego procentu.", starter=True)

add(10, "Nauka i kompetencje jako długofalowe zadanie państwa", "potencjal", "rekomendowane", "wzmocnienie", "konstytucja",
    "A058 A015 A040", [70, 73],
    "Art. 73 chroni wolność badań i ogłaszania ich wyników, a art. 70 edukację i autonomię szkół wyższych. Rozszerzenie dotyczy przewidywalnej polityki rozwoju zdolności.",
    "Państwo tworzy warunki trwałego rozwoju badań, umiejętności i wdrażania wiedzy, z poszanowaniem wolności nauki. Wieloletnie programy podlegają jawnej ocenie efektów i niezależnej ocenie merytorycznej.",
    "Może wspierać ciągłość inwestycji w ludzi i wiedzę ponad cyklem wyborczym.",
    "Konstytucyjna deklaracja bez finansowania niczego nie zapewni. Polityczna definicja naukowości mogłaby ograniczać wolność badań.",
    "Nie narzucać doktryny ani wyników badań. Chronić konkursowość, różne dziedziny, badania podstawowe i możliwość publikacji niekorzystnych wyników.",
    "Nie wpisywać na tym etapie stałego procentu PKB. Korea inspiruje zadaniem rozwojowym, Indie postawą poznawczą, a USA ograniczoną ochroną wynalazczości; nie dowodzi to samo skuteczności danego państwa.", starter=True)

add(11, "Zasoby strategiczne chronione jawnością i odpowiedzialnością", "potencjal", "debata", "nowe", "konstytucja",
    "A068 A075 A077", [5, 20, 21, 22, 64, 74, 216],
    "Konstytucja chroni własność, reguluje wywłaszczenie i zobowiązuje do ochrony środowiska. Nie ustanawia ogólnej wspólnej własności wszystkich zasobów naturalnych.",
    "Zasoby naturalne należące do państwa służą dobru wspólnemu i podlegają gospodarowaniu uwzględniającemu przyszłe pokolenia. Istotne koncesje i ich warunki są jawne, czasowe i poddane niezależnej kontroli.",
    "Może ograniczać nieprzejrzyste rozporządzanie zasobami i przenoszenie długoterminowych kosztów na społeczeństwo.",
    "Nieprecyzyjne pojęcie strategiczności może stać się uzasadnieniem arbitralnego przejmowania własności i rozdawania przywilejów.",
    "Zachować ochronę własności, odszkodowanie i sądową kontrolę. Oddzielić publiczną własność, reglamentację i zwykłe prywatne korzystanie; sprawdzić zobowiązania UE i umowy inwestycyjne.",
    "Inspiracja islandzka pochodzi z projektu z 2011 r. Propozycja dotyczy zasobów państwowych, a nie automatycznej nacjonalizacji gruntów, wód i przedsiębiorstw.")

add(12, "Raport o dobrostanie, który można sprawdzić", "potencjal", "rekomendowane", "wzmocnienie", "ustawa",
    "A003 A057", [61, 67, 68, 70, 74],
    "Konstytucja już zawiera obowiązki w obszarze zdrowia, edukacji, zabezpieczenia społecznego i środowiska. Osobny raport łączący ich wyniki może powstać ustawą.",
    "Władze przedstawiają publiczną ocenę skutków swoich działań dla jakości życia, zdrowia, wiedzy, środowiska i trwałości finansów. Metody oraz dane tej oceny podlegają niezależnej weryfikacji.",
    "Pozwala oceniać rozwój także poza bieżącym PKB i porównać obietnice z mierzalnymi rezultatami.",
    "Jeden wskaźnik szczęścia może ukryć koszty, nierówności lub zostać narzędziem propagandy.",
    "Używać zestawu wskaźników, pokazywać rozkłady i niepewność, publikować metodę. Raport nie może ograniczać praw jednostki w imię zbiorowego szczęścia.",
    "Najpierw pilotaż ustawowy i niezależna statystyka. Nie jest rekomendowany rozbudowany konstytucyjny indeks szczęścia ani obowiązek bycia szczęśliwym.")

add(13, "Prawo do wyjaśnienia decyzji opartej na danych", "prawa", "rekomendowane", "wzmocnienie", "konstytucja",
    "A055 A053", [47, 49, 51, 77],
    "Art. 51 już chroni dostęp do urzędowych danych o sobie, sprostowanie i usunięcie określonych informacji. Rozszerzenie dotyczy wyjaśnienia istotnych decyzji zautomatyzowanych, nie stworzenia prywatności od zera.",
    "Każdy ma prawo poznać istotne podstawy decyzji władzy publicznej dotyczącej jego praw, także gdy wykorzystano system automatyczny. Zapewnia się możliwość sprostowania danych oraz skutecznego zakwestionowania decyzji przed człowiekiem i sądem.",
    "Ułatwia wykrycie błędnych danych i zakwestionowanie odmowy świadczenia, uprawnienia lub dostępu do usługi.",
    "Ogólne żądanie ujawnienia całego kodu może naruszać bezpieczeństwo i nie dawać zrozumiałego wyjaśnienia.",
    "Wyjaśnienie ma dotyczyć podstaw decyzji i wpływu danych; chronić dane innych osób oraz kontrolowaną tajemnicę. Odwołanie musi pozwalać zmienić rozstrzygnięcie, a nie tylko potwierdzić wynik systemu.",
    "Sformułowanie dotyczące automatyzacji jest adaptacją przygotowaną przez AI; nie jest treścią brazylijskiego habeas data. Przed legislacją uzgodnić je z RODO, regulacjami AI i istniejącymi procedurami.", starter=True)

add(14, "Informacja potrzebna do obrony prawa także u prywatnego podmiotu", "prawa", "debata", "wzmocnienie", "konstytucja",
    "A053", [31, 47, 51, 61, 76],
    "Art. 61 obejmuje władze i także inne podmioty w określonym związku z zadaniami publicznymi i majątkiem publicznym. Nie jest ogólnym prawem dostępu do każdej prywatnej informacji potrzebnej w sporze.",
    "Ustawa zapewnia dostęp do informacji pozostających u podmiotu prywatnego, gdy są one niezbędne do ochrony konkretnego prawa i nie można uzyskać ich łagodniejszym środkiem. Odmowa podlega kontroli niezależnego sądu.",
    "Zmniejsza asymetrię informacji np. wobec operatora infrastruktury lub przedsiębiorcy, którego dane są kluczowe dla wykazania naruszenia.",
    "Zbyt szerokie żądania mogą ujawniać cudze dane i tajemnice handlowe albo służyć nękaniu konkurenta.",
    "Wykazać konkretny interes, konieczność i proporcjonalność. Sąd może ograniczyć zakres ujawnienia, zarządzić anonimizację i zapewnić ochronę tajemnicy.",
    "Najpierw wskazać luki w obecnych postępowaniach i ustawach sektorowych. Konstytucja może gwarantować zasadę; katalog dokumentów i procedura należą do ustawy.")

add(15, "Egzekwowalna odpowiedzialność za środowisko i przyszłe pokolenia", "potencjal", "rekomendowane", "wzmocnienie", "konstytucja",
    "A054 A001 A002", [5, 74, 81, 86],
    "Art. 74 już mówi o bezpieczeństwie ekologicznym współczesnego i przyszłych pokoleń. Art. 81 odsyła dochodzenie wskazanych praw, w tym art. 74, do granic określonych ustawą.",
    "Państwo zapobiega poważnym, nieodwracalnym szkodom środowiska oraz uzasadnia wpływ istotnych decyzji na przyszłe pokolenia. Ustawa zapewnia skuteczną kontrolę sądową i reprezentację interesu środowiska.",
    "Przenosi uwagę z nowego hasła na możliwość zakwestionowania decyzji i naprawienia szkody.",
    "Nieograniczona legitymacja procesowa i abstrakcyjny zakaz szkody mogą sparaliżować także potrzebne inwestycje.",
    "Określić próg istotności, podstawy naukowe, proporcjonalność i odpowiedzialność sprawcy. Uzgodnić zakres art. 81 i finansowanie ochrony.",
    "Prawa natury z Ekwadoru są wariantem dalej idącym. Rekomendacja: najpierw ochrona proceduralna i możliwość dochodzenia naprawy, bez kopiowania bhutańskiego progu 60% lasów.")

add(16, "Podstawowy dostęp do wody i sanitacji", "prawa", "debata", "nowe", "konstytucja",
    "A104", [31, 64, 68, 74, 81],
    "Obecna Konstytucja chroni zdrowie i środowisko, ale nie nazywa osobno prawa do wody pitnej i sanitacji. Szczegółowy stan ustaw wymaga odrębnego przeglądu.",
    "Każdemu zapewnia się dostęp do bezpiecznej wody i podstawowej sanitacji w zakresie koniecznym dla godnego życia. Władze ustalają warunki stopniowej realizacji oraz ochrony osób, które nie mogą ponieść podstawowych kosztów.",
    "Ustanawia czytelny cel ochrony na czas ubóstwa, suszy i awarii infrastruktury.",
    "Nieograniczone prawo do darmowej wody może przerzucić koszty na innych odbiorców i osłabiać inwestycje.",
    "Rozróżnić podstawowe minimum i pozostałe zużycie; określić finansowanie, standard jakości i tryb awaryjny. Nie tworzyć automatycznego monopolu właścicielskiego.",
    "Z Urugwaju przejęty jest cel ochrony dostępu. Zastrzeżenie usług dla podmiotów państwowych jest osobną decyzją, której tu nie rekomendujemy.")

add(17, "Prawa społeczne z obowiązkiem wykazania postępu", "prawa", "debata", "wzmocnienie", "konstytucja",
    "A050 A048", [67, 68, 75, 77, 81],
    "Konstytucja już przewiduje zabezpieczenie społeczne, ochronę zdrowia i politykę mieszkaniową. Zakres dochodzenia poszczególnych praw jest różny; art. 81 obejmuje m.in. art. 75, a nie wszystkie prawa społeczne.",
    "Władze podejmują rozsądne i mierzalne działania służące realizacji praw społecznych w granicach dostępnych zasobów. Poważne ograniczenie ochrony wymaga publicznego uzasadnienia i możliwości kontroli sądowej.",
    "Pozwala pytać o plan, priorytety i skutki bez obiecywania każdemu natychmiastowego mieszkania na koszt państwa.",
    "Sądy mogą przejąć decyzje o podziale budżetu albo pozostać bezradne wobec ogólnikowego powołania się na brak środków.",
    "Określić standard kontroli, obowiązek pokazania zasobów i ochronę przed arbitralnością. Wymagać planu naprawy, pozostawiając władzom wybór zgodnych z prawami środków.",
    "RPA jest inspiracją testu rozsądnych działań. Nigeria pokazuje przeciwny biegun ograniczenia sądowego dochodzenia celów; wyłączenie całej ochrony socjalnej nie jest rekomendowane.")

add(18, "Równość obejmująca neuroróżnorodność i autonomię", "prawa", "debata", "wzmocnienie", "ustawa",
    "A123", [30, 32, 47, 69, 70],
    "Godność, zakaz dyskryminacji, prywatność i pomoc osobom z niepełnosprawnościami są już chronione. Brak osobnego słowa neuroróżnorodność nie oznacza braku ochrony konstytucyjnej.",
    "Ochrona równości obejmuje różnorodność funkcjonowania poznawczego i komunikowania się. Władze zapewniają racjonalne dostosowania i wspierają autonomię z poszanowaniem indywidualnych potrzeb.",
    "Może poprawić projektowanie edukacji, usług i postępowań bez sprowadzania osoby do diagnozy.",
    "Sztywny katalog rozpoznań może wykluczać osoby bez diagnozy, a paternalistyczna pomoc ograniczać ich samodzielność.",
    "Chronić zgodę, komunikację i zdolność do samodzielnych decyzji. Dostosowania powinny zależeć od rzeczywistej potrzeby, mieć procedurę odmowy i odwołania.",
    "Inspiracja pochodzi z projektu Chile z 2022 r., nie z uchwalonej konstytucji. Najpierw audyt i wykonanie ustawowe; konstytucyjny katalog nie powinien zastępować usług.")

add(19, "Obywatelska inicjatywa zmiany konstytucji", "udzial", "debata", "nowe", "konstytucja",
    "A066", [4, 118, 235],
    "Obywatele mają inicjatywę ustawodawczą w art. 118 ust. 2. Art. 235 nie przyznaje im bezpośredniej inicjatywy zmiany Konstytucji.",
    "Określona w Konstytucji grupa obywateli może przedłożyć projekt jej zmiany. Projekt podlega publicznej kontroli dopuszczalności, debacie i temu samemu podwyższonemu trybowi uchwalenia co inne projekty.",
    "Otwiera agendę konstytucyjną na inicjatywy spoza parlamentu i urzędu prezydenta.",
    "Bardzo niski próg umożliwi stałą kampanię plebiscytową, a bardzo wysoki utrwali przewagę dobrze finansowanych organizacji.",
    "Jawne finansowanie, dostępny sposób zbierania podpisów, kontrola ich poprawności i jednolitość przedmiotu. Nie znosić ochrony praw ani traktować samych podpisów jako przyjęcia zmiany.",
    "Próg i terminy wymagają polskiej symulacji, nie prostego przeniesienia szwajcarskich liczb. Rozstrzygnąć relację z klauzulą rdzenia i referendum zatwierdzającym.")

add(20, "Obywatelskie referendum kontrolujące ustawę", "udzial", "debata", "nowe", "konstytucja",
    "A067 A069", [4, 125, 235],
    "Art. 125 przewiduje referendum ogólnokrajowe zarządzane przez wskazane organy. Nie ustanawia samoczynnego prawa obywateli do poddania przyjętej ustawy pod referendum po zebraniu podpisów.",
    "Obywatele mogą w określonym terminie zażądać referendum nad wskazaną ustawą. Warunki dopuszczalności i skutki wyniku określa Konstytucja, z zachowaniem sądowej ochrony praw i ciągłości podstawowych zadań państwa.",
    "Daje narzędzie reakcji między wyborami i może wymuszać lepsze uzasadnianie kontrowersyjnych ustaw.",
    "Może wzmacniać kampanie oparte na dezinformacji, utrudniać budżetowanie i skłaniać do bojkotu przy źle wybranym progu frekwencji.",
    "Ustalić wyłączenia, termin, finansowanie kampanii, neutralną informację i kontrolę pytania. Nie dopuszczać prostego głosowania odbierającego mniejszościom podstawowe prawa.",
    "Wariant islandzki jest projektem. Szwajcarski mechanizm wymaga dopasowania do polskiej skali i ustroju; przeniesienie progów ani automatyczne zawieszanie każdej ustawy nie są rekomendowane.")

add(21, "Uczestnictwo w budżecie z obowiązkiem odpowiedzi", "udzial", "rekomendowane", "wzmocnienie", "ustawa",
    "A057", [4, 61, 63, 167, 219],
    "Obecna Konstytucja daje prawo do informacji i petycji, reguluje też budżet i finanse samorządu. Szczegółową procedurę konsultacji można rozwinąć ustawowo.",
    "Przed przyjęciem istotnych planów finansowych władze udostępniają zrozumiałą informację i umożliwiają udział zainteresowanych. Po konsultacji publikują odpowiedź wyjaśniającą przyjęcie lub odrzucenie najważniejszych uwag.",
    "Zwiększa szansę wykrycia kosztów i potrzeb pomijanych przy podejmowaniu decyzji.",
    "Konsultacje mogą stać się rytuałem, premiować najgłośniejsze grupy albo ujawniać szczegóły chronione ze względów bezpieczeństwa.",
    "Zapewnić dostępność, realistyczny czas i odpowiedź na argumenty. Rozróżnić konsultację, budżet obywatelski i decyzję parlamentu; kontrolować wyjątki niejawności.",
    "Rekomendacja: najpierw ustawowy standard konsultacji. Konstytucja może chronić ogólną zasadę jawności, bez przenoszenia całego budżetu do głosowań internetowych.")

add(22, "Ciągłość państwa także podczas utraty infrastruktury", "potencjal", "rekomendowane", "wzmocnienie", "ustawa",
    "A129", [5, 26, 126, 146, 228, 234],
    "Ochrona państwa, ciągłości władzy i działania w kryzysie ma już podstawy konstytucyjne. Organizacja kopii rejestrów, łączności i zastępczych miejsc pracy jest przede wszystkim zadaniem ustawowym i wykonawczym.",
    "Władze zapewniają ciągłość prawnej tożsamości państwa, ochronę rejestrów i możliwość wykonywania podstawowych usług w razie utraty infrastruktury. Środki awaryjne zachowują rozliczalność i kontrolę sądową.",
    "Kieruje uwagę na odporność usług, dokumentów i praw obywateli podczas cyberataku, katastrofy lub wojny.",
    "Ciągłość może stać się pretekstem do trwałego nadzoru, obchodzenia wyborów i przesyłania danych bez ochrony.",
    "Wymagać testów, bezpieczeństwa kopii, minimalizacji danych i legalnej sukcesji. Nie utożsamiać ciągłości urzędów z bezterminowym utrzymaniem ich obecnej obsady.",
    "Tuvalu inspiruje myśleniem o trwałości państwa. Polski szkic nie odtwarza przepisu o zalaniu terytorium ani nie rozstrzyga uznania międzynarodowego.")

add(23, "Dostęp do służby publicznej bez rodzinnych przywilejów", "udzial", "rekomendowane", "wzmocnienie", "ustawa",
    "A125", [32, 60, 103, 107, 153],
    "Art. 60 gwarantuje obywatelom korzystającym z pełni praw publicznych równy dostęp do służby publicznej. Art. 153 przewiduje zawodową i politycznie neutralną służbę cywilną w administracji rządowej.",
    "Obsadzanie zawodowych stanowisk publicznych opiera się na jawnych kryteriach kompetencji i bezstronnej procedurze. Osoba decydująca o naborze ujawnia konflikt interesów i nie rozstrzyga o zatrudnieniu osoby bliskiej.",
    "Wzmacnia profesjonalizm i zaufanie do awansu opartego na kwalifikacjach.",
    "Ogólny zakaz dynastii może karać za pokrewieństwo i naruszać prawo wyboru kandydatów przez obywateli.",
    "Rozróżnić zawodową administrację i stanowiska pochodzące z wyboru. Stosować wyłączenie decydenta, kontrolę konkursu i odwołanie, zamiast dziedzicznej dyskwalifikacji.",
    "Filipiny są inspiracją problemu, nie gotowym polskim przepisem. Rekomendacja: wykonanie ustawowe, z odrębnym uregulowaniem stanowisk politycznych i zarządzania podmiotami publicznymi.")

add(24, "Jasny podział kompetencji prezydenta i rządu", "ustroj", "debata", "wzmocnienie", "konstytucja",
    "A063 A119", [10, 126, 133, 144, 146, 189],
    "Art. 146 powierza politykę wewnętrzną i zagraniczną Radzie Ministrów; art. 133 ust. 3 wymaga współdziałania prezydenta z premierem i ministrem. Istnieje też tryb sporów kompetencyjnych w art. 189.",
    "W wariancie parlamentarnym Rada Ministrów prowadzi politykę państwa, a Prezydent wykonuje wyraźnie wskazane funkcje reprezentacyjne i gwarancyjne. Spór o kompetencję rozstrzyga niezależny organ w trybie zapewniającym ciągłość niezbędnych działań.",
    "Może zmniejszyć koszt sprzecznych poleceń i sporów o reprezentowanie państwa.",
    "Odebranie prezydentowi kompetencji przy zachowaniu silnego mandatu wyborczego może tworzyć nową frustrację, a arbitraż może zostać upolityczniony.",
    "Wybrać spójny model wraz ze sposobem wyboru, wetem, kontrasygnatą i odpowiedzialnością. Nie łączyć dominującego prezydenta, słabego parlamentu i fasadowej kontroli.",
    "To wariant do debaty, nie teza, że obecna Konstytucja nie dzieli kompetencji. Ekwador i San Marino pokazują inne konstrukcje; propozycja nie kopiuje wzajemnego skracania kadencji ani dwóch głów państwa.")


AVOID = [
    dict(id="N01", title="Ustawy wyłączające podstawowe prawa decyzją większości", sources="A044 A087", severity="critical",
         reason="Wyjątek może stać się zwykłym sposobem obchodzenia kontroli praw. Kanadyjska klauzula dotyczy określonych praw i ma czasowy charakter; nie należy przedstawiać jej jako swobodnego uchylania całej konstytucji.",
         alternative="Stosować test proporcjonalności i kontrolowane stany nadzwyczajne zamiast politycznej zgody na naruszenie prawa."),
    dict(id="N02", title="Dożywotnia władza, reset kadencji i konstytucja dla jednej osoby", sources="A089 A112 A126 A127", severity="critical",
         reason="Usuwa przewidywalną, pokojową zmianę przywódcy i otwiera drogę do personalizacji państwa.",
         alternative="Zachować limity, policzyć wcześniejsze kadencje i ustanowić neutralne przepisy przejściowe."),
    dict(id="N03", title="Wyłączenie sądów i rządowe ustawy ponad konstytucją", sources="A022 A023 A095", severity="critical",
         reason="Sprawność okupiona likwidacją odpowiedzialności utrudnia naprawienie błędu władzy. Niemiecki przykład z 1933 r. jest ostrzeżeniem historycznym.",
         alternative="Dopuszczać tylko wąskie, czasowe uprawnienia kryzysowe z realną kontrolą i możliwością zaskarżenia."),
    dict(id="N04", title="Armia jako uprzywilejowany uczestnik polityki", sources="A028 A029 A030", severity="critical",
         reason="Gwarantowane mandaty i blokowanie zmian przez wojskowych ograniczają równą reprezentację i cywilną kontrolę.",
         alternative="Zachować art. 26 ust. 2 obecnej Konstytucji: neutralność polityczną i demokratyczną kontrolę sił zbrojnych."),
    dict(id="N05", title="Warunki obywatelstwa i praw oparte na rasie lub wyznaniu", sources="A017 A021 A018", severity="critical",
         reason="Przeniesienie takich kryteriów prowadziłoby do wykluczenia ludzi ze względu na ich cechy i przekonania. Historyczny kontekst Haiti nie jest wzorem dla współczesnej Polski.",
         alternative="Chronić równość, wolność sumienia i obywatelstwo bez takich kategorii wykluczających."),
    dict(id="N06", title="Automatyczne głosowanie nad wszystkim bez ochrony praw", sources="A066 A067 A084", severity="major",
         reason="Demokracja bezpośrednia wymaga informacji, zasad finansowania i kontroli. Nadmierny próg może premiować bojkot, a brak zabezpieczeń narażać mniejszości.",
         alternative="Wyznaczyć zakres, kontrolę pytania i skutki wyniku; przetestować polskie progi zamiast kopiować je z zagranicy."),
    dict(id="N07", title="Kopiowanie jednego procentu lub modelu gospodarczego", sources="A002 A038 A105 A128", severity="major",
         reason="Sztywny wskaźnik lasów, długu lub waloryzacji nie zastąpi oceny warunków. Deklaracja braku podatków w tekście KRLD nie jest dowodem braku faktycznych obciążeń.",
         alternative="Wyznaczyć cel, zakres kontroli, jawne koszty i legalną reakcję na kryzys. Parametry poprzedzić symulacją."),
    dict(id="N08", title="Bezrefleksyjna rezygnacja ze zdolności obrony", sources="A013 A014 A106", severity="critical",
         reason="Rozwiązania Kostaryki, Japonii i Panamy mają różne teksty i otoczenie bezpieczeństwa. Samo powołanie się na nie nie uzasadnia likwidacji polskich zdolności obronnych.",
         alternative="Projektować obronę wraz z cywilną kontrolą, prawami obywateli i zobowiązaniami sojuszniczymi."),
]
