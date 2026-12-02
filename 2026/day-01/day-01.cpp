#include <iostream>
#include <fstream>
#include <string>
#include <unordered_map>
#include <queue>
#include <vector>

using namespace std;

int main() {
    unordered_map<int, int> counts;
    int id;
    ifstream ip("data.txt");
    if (ip.is_open()) {
        while (ip >> id) {
            counts[id]++;
        }
        ip.close();
    }

    priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> top_3;
    priority_queue<pair<int, int>, vector<pair<int, int>>> bot_3;

    for (const auto& [k, v] : counts) {
      if (top_3.size() < 3) {
        top_3.push({v, k});
      } else if (v > top_3.top().first) {
        top_3.pop();
        top_3.push({v, k});
      }

      if (bot_3.size() < 3) {
        bot_3.push({v, k});
      } else if (v < bot_3.top().first) {
        bot_3.pop();
        bot_3.push({v, k});
      }
    }

    long int res1 = 1, res2 = 1;

    while (!top_3.empty()) {
        res1 = res1 * top_3.top().second;
        top_3.pop();
    }

    while (!bot_3.empty()) {
        res2 = res2 * bot_3.top().second;
        bot_3.pop();
    }

    cout << "part 1: " << res1 << "\n";
    cout << "part 2: " << res2;
  }